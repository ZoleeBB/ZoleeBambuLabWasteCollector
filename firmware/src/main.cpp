#include <Arduino.h>
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <ArduinoMqttClient.h>
#include <WebServer.h>
#include <DNSServer.h>
#include <ESPmDNS.h>
#include <Preferences.h>
#include <Update.h>
#include <esp_task_wdt.h>
#include <esp_system.h>
#include <cJSON.h>
#include <time.h>
#include <atomic>
#include "logic.hpp"
#include "config.hpp"
#include "ui.hpp"

using namespace wc;
#include "build_version.hpp"
constexpr char VERSION[]=WC_VERSION;
constexpr uint8_t IR_RX=1,IR_TX=2,ENC_A=4,ENC_B=5,BTN=6,RED=43,GREEN=44,BLUE=9,IN1=7,IN2=8;
constexpr uint8_t CH1=0,CH2=1,CHR=2,CHG=3,CHB=4;
Config conf;
Preferences store, logs;
std::atomic<bool> inhibit{true}, portalWanted{false}, controlReady{false}, stopWanted{false}, printerTestWanted{false}, motorOn{false}, wifiUp{false}, setupMode{false}, persistOK{true};
std::atomic<uint32_t> stopBarrier{0};
std::atomic<int> faultNow{0};
QueueHandle_t inputQ, outQ;
SemaphoreHandle_t viewLock, logLock;
struct Msg { enum Type:uint8_t{Link,Report,Command,PauseConfirmed,Note} type; uint32_t at; wc::Print print; int16_t tray; char job[80]; Cmd cmd; Event event; int32_t a,b;};
struct Request{bool resume;uint32_t at;char job[80];};
struct LogRow{uint32_t seq,uptime,epoch;uint8_t code;int32_t a,b;};
LogRow ring[50]{};uint32_t eventSeq=0;
struct View {
 Saved saved; bool running,blocked,valid,observed,online,fresh,pending,inhibited;
 int16_t off,on,delta;uint32_t edges,rpmX10;uint8_t attempts;
 wc::Print printer;Cause cause; uint32_t uptime;
};
View view{};
volatile uint32_t encEdges=0;
portMUX_TYPE encMux=portMUX_INITIALIZER_UNLOCKED;
void IRAM_ATTR encoder(){portENTER_CRITICAL_ISR(&encMux);++encEdges;portEXIT_CRITICAL_ISR(&encMux);}
uint32_t getEdges(){portENTER_CRITICAL(&encMux);auto x=encEdges;portEXIT_CRITICAL(&encMux);return x;}
bool sendInput(const Msg& m){return xQueueSend(inputQ,&m,0)==pdTRUE;}
bool sendCommand(Cmd c){if(c==Cmd::Stop){stopBarrier=millis();stopWanted=true;return true;}Msg m{};m.type=Msg::Command;m.at=millis();m.cmd=c;return sendInput(m);}
void note(Event e,int a=0,int b=0){Msg m{};m.type=Msg::Note;m.event=e;m.a=a;m.b=b;sendInput(m);}
void safeMotor(){
 ledcWrite(CH1,0);ledcWrite(CH2,0);motorOn=false;
}
struct Io : Hooks {
 bool save(const Saved& s) override {
  if(store.putBytes("runtime",&s,sizeof(s))!=sizeof(s)){persistOK=false;faultNow=int(Fault::Storage);return false;}faultNow=int(s.fault);return true;
 }
 void drive(bool on) override {
  safeMotor();
  if(on&&!inhibit&&persistOK){
   ledcWrite(conf.settings.reverse?CH2:CH1,255u*conf.settings.pwm/100u);
   motorOn=true;
  }
 }
 void log(Event e,int32_t a=0,int32_t b=0) override {
  LogRow row{};row.seq=++eventSeq;row.uptime=millis()/1000;time_t t=time(nullptr);row.epoch=t>1700000000?uint32_t(t):0;
  row.code=uint8_t(e);row.a=a;row.b=b;size_t i=(row.seq-1)%50;char key[8];snprintf(key,sizeof(key),"e%02u",unsigned(i));
  if(logs.putBytes(key,&row,sizeof(row))!=sizeof(row)){persistOK=false;}
  xSemaphoreTake(logLock,portMAX_DELAY);ring[i]=row;xSemaphoreGive(logLock);
 }
 void request(bool r);
 void pause() override {request(false);}
 void resume() override {request(true);}
} io;
Logic logic(io);
void Io::request(bool r){
 Request q{};q.resume=r;q.at=millis();strncpy(q.job,logic.saved.job,sizeof(q.job)-1);
 if(xQueueSend(outQ,&q,0)!=pdTRUE)log(r?Event::ResumeFailed:Event::PauseFailed,-1);
}
View snapshot(){xSemaphoreTake(viewLock,portMAX_DELAY);View x=view;xSemaphoreGive(viewLock);return x;}
void copyView(uint32_t n,int off,int on,int delta,uint32_t edges,uint32_t rpm){
 View v{};v.saved=logic.saved;v.running=logic.running;v.blocked=logic.blocked;v.valid=logic.valid;v.observed=logic.observed;v.online=logic.online;v.fresh=logic.fresh(n);v.pending=logic.pending;v.inhibited=logic.inhibited;v.off=off;v.on=on;v.delta=delta;v.edges=edges;v.rpmX10=rpm;v.attempts=logic.attempts;v.printer=logic.printer;v.cause=logic.cause;v.uptime=n/1000;
 xSemaphoreTake(viewLock,portMAX_DELAY);view=v;xSemaphoreGive(viewLock);
}
void color(uint8_t r,uint8_t g,uint8_t b){int k=conf.settings.brightness;ledcWrite(CHR,r*k/100);ledcWrite(CHG,g*k/100);ledcWrite(CHB,b*k/100);}
uint8_t pulse(uint32_t n,uint32_t period){uint32_t p=n%period;return 20+235*(p<period/2?p:period-p)/(period/2);}
void renderLed(uint32_t n){
 if(logic.saved.fault!=Fault::None||!persistOK){color(n%250<125?255:0,0,0);return;}
 if(setupMode){color(0,0,n%800<400?255:30);return;}
 if(logic.pink){color(255,0,100);return;}
 if(logic.running){auto p=pulse(n,1400);color(0,p,p);return;}
 if(!wifiUp&&conf.ssid[0]&&(conf.settings.mode!=Mode::Local||!elapsed(n,logic.bootAt,15000))){color(0,0,n%800<400?255:30);return;}
 if(conf.settings.mode!=Mode::Local&&!logic.fresh(n)){auto p=n%2000<400?160:0;color(p,0,p);return;}
 if(logic.printer==wc::Print::Finished&&!elapsed(n,logic.activityAt,uint32_t(conf.settings.finishMin)*60000)){color(0,pulse(n,2500),0);return;}
 if(logic.printer==wc::Print::Running||logic.printer==wc::Print::Paused||(conf.settings.mode==Mode::Local&&!elapsed(n,logic.activityAt,300000))){color(0,255,0);return;}
 color(n%5000<100?255:0,n%5000<100?80:0,0);
}
void control(void*){
 esp_task_wdt_add(nullptr);
 Saved saved{};
 if(store.getBytesLength("runtime")==sizeof(saved)){store.getBytes("runtime",&saved,sizeof(saved));if(saved.magic!=Saved{}.magic){saved=Saved{};saved.fault=Fault::Storage;}}
 else if(store.isKey("runtime"))saved.fault=Fault::Storage;
 logic.boot(conf.settings,saved,millis());
 logic.inhibited=inhibit.load();controlReady=true;
 uint32_t optAt=millis(),buttonAt=0,debounceAt=0,rpmAt=millis(),rpmEdges=getEdges(),lastView=0;
 bool tx=false,btnRaw=false,btnState=false,longHandled=false,stoppedByPress=false;int off=0,on=0,delta=0;uint32_t rpm=0;
 digitalWrite(IR_TX,LOW);
 for(;;){
  uint32_t n=millis(),edges=getEdges();esp_task_wdt_reset();
  if(stopWanted.exchange(false))logic.command(Cmd::Stop,n,edges);
  if(inhibit||!persistOK){safeMotor();if(!logic.inhibited)logic.command(Cmd::Inhibit,n,edges);if(!persistOK)logic.saved.fault=Fault::Storage;}
  else if(logic.inhibited)logic.inhibited=false;
  bool raw=!digitalRead(BTN);
  if(raw!=btnRaw){btnRaw=raw;debounceAt=n;}
  if(btnState!=btnRaw&&elapsed(n,debounceAt,35)){
   btnState=btnRaw;
   if(btnState){buttonAt=n;longHandled=false;stoppedByPress=logic.running;if(stoppedByPress){stopBarrier=n;logic.command(Cmd::Stop,n,edges,true);}}
   else if(!longHandled&&!stoppedByPress){logic.command(Cmd::Button,n,edges,true);}
  }
  if(btnState&&!longHandled&&elapsed(n,buttonAt,8000)){
   longHandled=true;inhibit=true;logic.command(Cmd::Portal,n,edges);io.log(Event::Portal);portalWanted=true;
  }
  if(elapsed(n,optAt,20)){ // 20 ms settling per E0.2 RC filter
   optAt=n;int val=0;for(int i=0;i<5;i++)val+=analogRead(IR_RX);val/=5;
   if(!tx){off=val;digitalWrite(IR_TX,HIGH);tx=true;}
   else{
    on=val;digitalWrite(IR_TX,LOW);tx=false;delta=off-on;
    bool ok=off>100&&off<4000&&on<4000&&delta>=-100;
    int threshold=conf.settings.threshold+(logic.blocked?conf.settings.hysteresis:-int(conf.settings.hysteresis));
    logic.optical(n,ok,delta<threshold,edges,delta);
   }
  }
  Msg m{};for(int i=0;i<12&&xQueueReceive(inputQ,&m,0)==pdTRUE;i++){
   switch(m.type){
    case Msg::Link:logic.link(n,m.a);break;
    case Msg::Report:if(!elapsed(n,m.at,3000))logic.report(n,m.print,m.tray,m.job);break;
    case Msg::Command:if((!elapsed(n,m.at,1500)||m.cmd==Cmd::Stop)&&(m.cmd!=Cmd::Start||!stopBarrier||int32_t(m.at-stopBarrier.load())>0))logic.command(m.cmd,n,edges);break;
    case Msg::PauseConfirmed:if(!elapsed(n,m.at,3000)&&logic.fresh(n)&&logic.printer==wc::Print::Paused)logic.confirmPause(m.job);break;
    case Msg::Note:io.log(m.event,m.a,m.b);break;
   }
  }
  logic.tick(n,edges);
  if(elapsed(n,rpmAt,1000)){
   if(conf.settings.pulsesPerRev)rpm=uint64_t(edges-rpmEdges)*600000/(uint64_t(n-rpmAt)*conf.settings.pulsesPerRev);else rpm=0;
   rpmAt=n;rpmEdges=edges;
  }
  if(elapsed(n,lastView,50)){copyView(n,off,on,delta,edges,rpm);lastView=n;}
  renderLed(n);vTaskDelay(pdMS_TO_TICKS(5));
 }
}
WebServer web(80);DNSServer dns;
WiFiClient plain1,plain2;WiFiClientSecure tls1,tls2;
MqttClient mqtt1(plain1),mqtt2(plain2); // selected dynamically using separate objects for TLS
MqttClient secure1(tls1),secure2(tls2);
MqttClient *printerMQ=nullptr,*teleMQ=nullptr;
String reportTopic,requestTopic,base,deviceName,csrf;
bool lastPrinterLink=false,teleReady=false,rebootPending=false,setupConnecting=false,otaOK=false;
uint32_t fullRequestAt=0,reconnect1=0,reconnect2=0,lastPublish=0,setupAt=0,rebootAt=0,wifiTry=0;
Config candidate;
String setupResult;
struct Pending {bool active=false,resume=false,ack=false;uint32_t at=0;String seq,job;};
Pending transaction;
String currentJob; wc::Print currentPrint=wc::Print::Unknown;uint32_t currentReport=0;
bool currentFresh=false;
uint32_t serialCommand=0;
const char* printName(wc::Print p){switch(p){case wc::Print::Idle:return "IDLE";case wc::Print::Running:return "RUNNING";case wc::Print::Paused:return "PAUSE";case wc::Print::Finished:return "FINISH";case wc::Print::Failed:return "FAILED";default:return "UNKNOWN";}}
wc::Print decodePrint(const char* x){if(!x)return wc::Print::Unknown;if(!strcmp(x,"RUNNING")||!strcmp(x,"PREPARE")||!strcmp(x,"SLICING"))return wc::Print::Running;if(!strcmp(x,"PAUSE"))return wc::Print::Paused;if(!strcmp(x,"FINISH"))return wc::Print::Finished;if(!strcmp(x,"FAILED"))return wc::Print::Failed;if(!strcmp(x,"IDLE"))return wc::Print::Idle;return wc::Print::Unknown;}
const char* faultName(Fault f){switch(f){case Fault::Stall:return "STALL";case Fault::Congestion:return "CONGESTION";case Fault::Sensor:return "SENSOR";case Fault::Interrupted:return "INTERRUPTED";case Fault::Storage:return "STORAGE";default:return "NONE";}}
const char* modeName(Mode m){return m==Mode::Direct?"direct":m==Mode::Bridge?"bridge":"local";}
cJSON* field(cJSON* x,const char* key){return x?cJSON_GetObjectItemCaseSensitive(x,key):nullptr;}
const char* js(cJSON* x,const char* key){auto t=field(x,key);return cJSON_IsString(t)?t->valuestring:nullptr;}
int ji(cJSON* x,const char* key,int fallback){auto t=field(x,key);return cJSON_IsNumber(t)?t->valueint:fallback;}
bool jb(cJSON* x,const char* key,bool fallback){auto t=field(x,key);return cJSON_IsBool(t)?cJSON_IsTrue(t):fallback;}
int trayValue(cJSON* a){auto x=field(a,"tray_now");if(cJSON_IsNumber(x))return x->valueint;if(cJSON_IsString(x)){char* end;long v=strtol(x->valuestring,&end,10);if(*end==0&&end!=x->valuestring&&v>=0&&v<=255)return v;}return -1;}
void transactionCheck(){
 if(!transaction.active)return;
 if(elapsed(millis(),transaction.at,12000)){note(transaction.resume?Event::ResumeFailed:Event::PauseFailed);transaction.active=false;return;}
 if(!transaction.ack||!currentFresh||elapsed(millis(),currentReport,3000)||currentJob!=transaction.job)return;
 if(currentPrint==(transaction.resume?wc::Print::Running:wc::Print::Paused)){
  if(!transaction.resume){
   Msg m{};m.type=Msg::PauseConfirmed;m.at=millis();strlcpy(m.job,transaction.job.c_str(),sizeof(m.job));if(!sendInput(m)){note(Event::PauseFailed,-2);transaction.active=false;return;}
  }
  note(transaction.resume?Event::ResumeConfirmed:Event::PauseConfirmed);transaction.active=false;
 }
}
void parseReport(const String& body){
 if(currentFresh&&elapsed(millis(),currentReport,uint32_t(conf.settings.freshnessSec)*1000)){currentFresh=false;currentJob="";currentPrint=wc::Print::Unknown;}
 cJSON* root=cJSON_Parse(body.c_str());if(!root)return;
 auto p=field(root,"print");
 if(p){
  const char* command=js(p,"command"),*seq=js(p,"sequence_id"),*result=js(p,"result");
  if(transaction.active&&command&&seq&&transaction.seq==seq&&String(command)==(transaction.resume?"resume":"pause")){
   if(result&&!strcasecmp(result,"success"))transaction.ack=true;
   else if(result){note(transaction.resume?Event::ResumeFailed:Event::PauseFailed);transaction.active=false;}
  }
  wc::Print state=decodePrint(js(p,"gcode_state"));int tray=trayValue(field(p,"ams"));
  const char* job=js(p,"subtask_id");if(!job||!*job||!strcmp(job,"0"))job=js(p,"task_id");
  if(job&&*job&&strcmp(job,"0")&&strlen(job)<80){currentJob=job;}
  if(state!=wc::Print::Unknown){currentPrint=state;currentFresh=true;}
  if(state!=wc::Print::Unknown||tray>=0||job||(command&&!strcmp(command,"push_status"))){
   if(currentFresh){currentReport=millis();Msg m{};m.type=Msg::Report;m.at=currentReport;m.print=state;m.tray=tray;strlcpy(m.job,currentJob.c_str(),sizeof(m.job));sendInput(m);}
  }
 }
 cJSON_Delete(root);transactionCheck();
}
bool publish(MqttClient* c,const String& t,const String& value,bool retain=false,int qos=0){
 if(!c||!c->connected())return false;
 if(!c->beginMessage(t,(unsigned long)value.length(),retain,qos))return false;
 if(c->print(value)!=value.length()){c->stop();return false;}return c->endMessage()==1;
}
void receive(MqttClient* c,int bytes,bool printer){
 String topic=c->messageTopic();bool retain=c->messageRetain();bool duplicate=c->messageDup();
 if(bytes<0||bytes>49152){c->stop();return;}
 String body;if(!body.reserve(bytes+1)){c->stop();return;}uint32_t started=millis();
 while(int(body.length())<bytes&&!elapsed(millis(),started,2500)){int octet=c->read();if(octet>=0)body+=char(octet);else delay(1);}
 if(int(body.length())!=bytes){c->stop();return;}if(retain)return;
 if(printer&&topic==reportTopic){parseReport(body);return;}
 if(c!=teleMQ||!conf.remote||duplicate)return;
 if(topic==base+"/command"||topic==base+"/command/start"||topic==base+"/command/stop"||topic==base+"/command/reset"){
  body.trim();body.toLowerCase();
  if(topic!=base+"/command"){if(body!="1"&&body!="true")return;body=topic.substring(topic.lastIndexOf('/')+1);}
  if(body=="start"||body=="kotr")sendCommand(Cmd::Start);
  else if(body=="stop")sendCommand(Cmd::Stop);
  else if(body=="reset")sendCommand(Cmd::Reset);
 }
}
void cb1(int n){receive(printerMQ,n,true);}
void cb2(int n){receive(teleMQ,n,false);}
void establishTopics(){
 base=conf.prefix;
 if(conf.settings.mode==Mode::Direct){reportTopic="device/"+String(conf.serial)+"/report";requestTopic="device/"+String(conf.serial)+"/request";printerMQ=conf.printer.tls?&secure1:&mqtt1;}
 if(conf.settings.mode==Mode::Bridge){reportTopic=conf.report;requestTopic=conf.request;printerMQ=conf.printer.tls?&secure1:&mqtt1;teleMQ=printerMQ;}
 if(conf.settings.mode!=Mode::Bridge&&conf.extraBroker)teleMQ=conf.telemetry.tls?&secure2:&mqtt2;
}
bool connectMqtt(MqttClient* c,Broker& b,bool printer,bool tele){
 if(!c||!b.host[0])return false;
 if(b.tls){
  WiFiClientSecure& tls=(c==&secure1)?tls1:tls2;
  if(b.insecure)tls.setInsecure();else {if(!b.ca[0])return false;tls.setCACert(b.ca);}
  tls.setHandshakeTimeout(5);
 }
 c->setId((deviceName+(printer?"-p":"-t")).c_str());
 c->setCleanSession(true);c->setConnectionTimeout(3000);c->setKeepAliveInterval(15000);
 c->setUsernamePassword(b.user,b.pass);
 c->setTxPayloadSize(2048);
 if(tele){c->beginWill(base+"/availability",true,0);c->print("offline");c->endWill();}
 c->onMessage(printer?cb1:cb2);
 if(!c->connect(b.host,b.port))return false;
 if(printer){currentFresh=false;currentJob="";currentPrint=wc::Print::Unknown;c->subscribe(reportTopic,0);}
 if(tele){c->subscribe(base+"/command",0);c->subscribe(base+"/command/+",0);publish(c,base+"/availability","online",true);}
 if(printer)publish(c,requestTopic,"{\"pushing\":{\"sequence_id\":\"0\",\"command\":\"pushall\",\"version\":1,\"push_target\":1}}");
 return true;
}
void handleRequest(){
 Request r{};while(xQueueReceive(outQ,&r,0)==pdTRUE){
  bool valid=conf.settings.pause&&(!r.resume||conf.settings.resume)&&!elapsed(millis(),r.at,1500)&&printerMQ&&printerMQ->connected()&&currentFresh&&!elapsed(millis(),currentReport,3000)&&currentPrint==(r.resume?wc::Print::Paused:wc::Print::Running)&&!transaction.active;
  if(r.resume)valid=valid&&r.job[0]&&currentJob==r.job&&faultNow==int(Fault::None)&&!inhibit;else valid=valid&&faultNow!=int(Fault::None);
  if(!valid){note(r.resume?Event::ResumeFailed:Event::PauseFailed);continue;}
  transaction={};transaction.resume=r.resume;transaction.job=r.job;transaction.seq=String(++serialCommand);transaction.at=millis();
  String payload="{\"print\":{\"sequence_id\":\""+transaction.seq+"\",\"command\":\""+String(r.resume?"resume":"pause")+"\",\"param\":\"\"}}";
  if(publish(printerMQ,requestTopic,payload,false,0)){transaction.active=true;note(r.resume?Event::ResumeSent:Event::PauseSent);}
  else note(r.resume?Event::ResumeFailed:Event::PauseFailed);
 }
}
String jsonText(cJSON* x){char* p=cJSON_PrintUnformatted(x);String s=p?p:"{}";if(p)cJSON_free(p);cJSON_Delete(x);return s;}
#define JN(x,k,v) cJSON_AddNumberToObject(x,k,v)
#define JB(x,k,v) cJSON_AddBoolToObject(x,k,v)
#define JS(x,k,v) cJSON_AddStringToObject(x,k,v)
String stateJson(){
 auto v=snapshot();cJSON* j=cJSON_CreateObject();
 JS(j,"version",VERSION);JS(j,"mode",modeName(conf.settings.mode));JS(j,"printer",printName(v.printer));JS(j,"fault",faultName(v.saved.fault));
 JB(j,"motor",v.running);JB(j,"blocked",v.blocked);JB(j,"sensorValid",v.valid);JB(j,"fresh",v.fresh);JB(j,"mqtt",v.online);JB(j,"wifi",wifiUp);JB(j,"pending",v.pending);JB(j,"enabled",conf.settings.enabled&&!v.inhibited);JB(j,"pauseOwned",v.saved.pauseOwned);JB(j,"storageOK",persistOK);JB(j,"telemetry",teleMQ&&teleMQ->connected());
 JN(j,"off",v.off);JN(j,"on",v.on);JN(j,"delta",v.delta);JN(j,"edges",v.edges);JN(j,"rpm",v.rpmX10/10.0);JN(j,"attempts",v.attempts);JN(j,"tray",v.saved.tray);JN(j,"uptime",v.uptime);
 JN(j,"starts",v.saved.starts);JN(j,"completed",v.saved.completed);JN(j,"optical",v.saved.optical);JN(j,"changes",v.saved.changes);JN(j,"faults",v.saved.faults);JN(j,"motorSec",v.saved.motorSec);
 JS(j,"ip",WiFi.localIP().toString().c_str());JS(j,"prefix",base.c_str());return jsonText(j);
}
void publishState(){
 if(!teleMQ||!teleMQ->connected())return;
 auto v=snapshot();publish(teleMQ,base+"/state",stateJson(),true);publish(teleMQ,base+"/fault",faultName(v.saved.fault),true);
 publish(teleMQ,base+"/motor",v.running?"1":"0",true);publish(teleMQ,base+"/blocked",v.blocked?"1":"0",true);publish(teleMQ,base+"/printer",printName(v.printer),true);publish(teleMQ,base+"/optical",String(v.saved.optical),true);publish(teleMQ,base+"/filament_changes",String(v.saved.changes),true);publish(teleMQ,base+"/connected",v.fresh?"1":"0",true);publish(teleMQ,base+"/fault_code",String(int(v.saved.fault)),true);publish(teleMQ,base+"/pending",v.pending?"1":"0",true);
}
Preferences configStore;
void respond(int code,const String& s){web.sendHeader("Cache-Control","no-store");web.send(code,"application/json; charset=utf-8",s);}
bool auth(){if(!conf.webUser[0]||web.authenticate(conf.webUser,conf.webPass))return true;web.requestAuthentication();return false;}
bool mutation(){if(!auth())return false;if(web.header("X-WC-CSRF")!=csrf&&web.arg("token")!=csrf){respond(403,"{\"error\":\"token\"}");return false;}return true;}
void stopForService(){
 inhibit=true;uint32_t t=millis();while((motorOn||!snapshot().inhibited)&&!elapsed(millis(),t,700))delay(10);
}
bool validTopic(const char* x){return x[0]&&!strchr(x,'#')&&!strchr(x,'+')&&x[0]!='/'&&x[strlen(x)-1]!='/';}
template<size_t N> bool setStr(cJSON* obj,const char* key,char(&dest)[N],bool secret=false){
 const char* s=js(obj,key);if(!s)return field(obj,key)==nullptr;
 if(secret&&!*s)return true;
 if(strlen(s)>=N)return false;strlcpy(dest,s,N);return true;
}
bool bounds(cJSON* obj,const char* key,int lo,int hi,int current,int& out){
 auto f=field(obj,key);if(!f){out=current;return true;}if(!cJSON_IsNumber(f)||f->valuedouble!=f->valueint||f->valueint<lo||f->valueint>hi)return false;out=f->valueint;return true;
}
bool brokerParse(cJSON* j,Broker& b){
 if(!j)return true;if(!cJSON_IsObject(j))return false;
 int port=b.port;if(!bounds(j,"port",1,65535,b.port,port))return false;b.port=port;
 if(!setStr(j,"host",b.host)||!setStr(j,"user",b.user)||!setStr(j,"pass",b.pass,true)||!setStr(j,"ca",b.ca))return false;
 if(jb(j,"clearPass",false))b.pass[0]=0;
 b.tls=jb(j,"tls",b.tls);b.insecure=jb(j,"insecure",b.insecure);
 return !b.host[0]||!b.tls||b.insecure||b.ca[0];
}
bool parseConfig(cJSON* j,Config& c){
 if(!cJSON_IsObject(j))return false;
 auto& s=c.settings;
 const char* mode=js(j,"mode");if(mode){if(!strcmp(mode,"local"))s.mode=Mode::Local;else if(!strcmp(mode,"direct"))s.mode=Mode::Direct;else if(!strcmp(mode,"bridge"))s.mode=Mode::Bridge;else return false;}
 if(!setStr(j,"ssid",c.ssid)||!setStr(j,"wifiPass",c.wifiPass,true)||!setStr(j,"serial",c.serial)||!setStr(j,"report",c.report)||!setStr(j,"request",c.request)||!setStr(j,"prefix",c.prefix)||!setStr(j,"webUser",c.webUser)||!setStr(j,"webPass",c.webPass,true))return false;
 if(jb(j,"clearWifi",false))c.wifiPass[0]=0;
 if(jb(j,"clearWeb",false)||!c.webUser[0]){c.webUser[0]=c.webPass[0]=0;}
 if(c.webUser[0]&&!c.webPass[0])return false;
 if(!validTopic(c.prefix)||!validTopic(c.report)||!validTopic(c.request)||!strcmp(c.report,c.request))return false;
 if(!brokerParse(field(j,"printer"),c.printer)||!brokerParse(field(j,"telemetry"),c.telemetry))return false;
 if(s.mode==Mode::Direct){if(!c.printer.host[0]||!c.serial[0]||strspn(c.serial,"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789")!=strlen(c.serial)||!c.printer.pass[0])return false;c.printer.tls=true;c.printer.port=8883;strlcpy(c.printer.user,"bblp",sizeof(c.printer.user));if(!c.printer.insecure&&!c.printer.ca[0])return false;}
 if(s.mode==Mode::Bridge&&!c.printer.host[0])return false;
 c.english=jb(j,"english",c.english);c.extraBroker=jb(j,"extraBroker",c.extraBroker);c.remote=jb(j,"remote",c.remote);
 if(c.extraBroker&&s.mode!=Mode::Bridge&&!c.telemetry.host[0])return false;
 #define NUM(k,lo,hi) {int v;if(!bounds(j,#k,lo,hi,s.k,v))return false;s.k=v;}
 NUM(runSec,2,60);NUM(delaySec,0,600);NUM(filterMs,40,500);NUM(blockSec,1,60);NUM(retrySec,1,30);NUM(stallMs,200,2000);NUM(freshnessSec,5,120);NUM(finishMin,1,120);NUM(periodicSec,0,3600);NUM(retries,1,3);NUM(pwm,10,100);NUM(brightness,1,100);NUM(threshold,30,3500);NUM(hysteresis,5,500);NUM(minEdges,1,1000);NUM(pulsesPerRev,0,65535);
 #undef NUM
 s.enabled=jb(j,"enabled",s.enabled);s.calibrated=jb(j,"calibrated",s.calibrated);s.pause=jb(j,"pause",s.pause)&&s.mode!=Mode::Local;s.resume=jb(j,"resume",s.resume)&&s.pause;s.finish=jb(j,"finish",s.finish);s.fallback=jb(j,"fallback",s.fallback);s.reverse=jb(j,"reverse",s.reverse);
 if(s.threshold<=s.hysteresis||s.threshold+s.hysteresis>3900||(s.enabled&&!s.calibrated))return false;
 return true;
}
cJSON* brokerJson(const Broker& b){
 cJSON* j=cJSON_CreateObject();JS(j,"host",b.host);JN(j,"port",b.port);JS(j,"user",b.user);JS(j,"ca",b.ca);JB(j,"tls",b.tls);JB(j,"insecure",b.insecure);JB(j,"hasPass",b.pass[0]);return j;
}
String configJson(){
 auto& c=conf;auto& s=c.settings;cJSON* j=cJSON_CreateObject();
 JS(j,"mode",modeName(s.mode));JS(j,"ssid",c.ssid);JS(j,"serial",c.serial);JS(j,"prefix",c.prefix);JS(j,"report",c.report);JS(j,"request",c.request);JS(j,"webUser",c.webUser);JB(j,"hasWebPass",c.webPass[0]);JB(j,"hasWifiPass",c.wifiPass[0]);JB(j,"english",c.english);JB(j,"extraBroker",c.extraBroker);JB(j,"remote",c.remote);JB(j,"setup",setupMode);
 cJSON_AddItemToObject(j,"printer",brokerJson(c.printer));cJSON_AddItemToObject(j,"telemetry",brokerJson(c.telemetry));
 #define N(k) JN(j,#k,s.k)
 N(runSec);N(delaySec);N(filterMs);N(blockSec);N(retrySec);N(stallMs);N(freshnessSec);N(finishMin);N(periodicSec);N(retries);N(pwm);N(brightness);N(threshold);N(hysteresis);N(minEdges);N(pulsesPerRev);
 #undef N
 #define B(k) JB(j,#k,s.k)
 B(enabled);B(calibrated);B(pause);B(resume);B(finish);B(fallback);B(reverse);
 #undef B
 return jsonText(j);
}
String logJson(){
 LogRow copy[50];xSemaphoreTake(logLock,portMAX_DELAY);memcpy(copy,ring,sizeof(copy));xSemaphoreGive(logLock);
 // Sort newest first, including across restart; empty entries omitted.
 for(int i=0;i<50;i++)for(int k=i+1;k<50;k++)if(copy[k].seq>copy[i].seq){auto t=copy[k];copy[k]=copy[i];copy[i]=t;}
 cJSON* a=cJSON_CreateArray();for(auto& r:copy){if(!r.seq)continue;auto j=cJSON_CreateObject();JN(j,"seq",r.seq);JN(j,"epoch",r.epoch);JN(j,"uptime",r.uptime);JN(j,"event",r.code);JN(j,"a",r.a);JN(j,"b",r.b);cJSON_AddItemToArray(a,j);}
 return jsonText(a);
}
void saveConfig(){
 if(!mutation())return;
 String raw=web.arg("plain");if(raw.length()>18000){respond(413,"{\"error\":\"size\"}");return;}
 auto j=cJSON_Parse(raw.c_str());
 candidate=conf;bool ok=parseConfig(j,candidate);cJSON_Delete(j);if(!conf.ssid[0])candidate.settings.enabled=false;
 if(!ok){respond(400,"{\"error\":\"invalid\"}");return;}
 if(setupConnecting||rebootPending){respond(409,"{\"error\":\"busy\"}");return;}
 if(!setupMode&&(strcmp(candidate.ssid,conf.ssid)||strcmp(candidate.wifiPass,conf.wifiPass))){respond(409,"{\"error\":\"use_physical_setup\"}");return;}
 stopForService();
 if(motorOn||!snapshot().inhibited){respond(503,"{\"error\":\"motor\"}");return;}
 if(strcmp(candidate.ssid,conf.ssid)||strcmp(candidate.wifiPass,conf.wifiPass)||setupMode){
  if(!candidate.ssid[0]){respond(400,"{\"error\":\"ssid\"}");return;}
  setupResult="connecting";setupConnecting=true;setupAt=millis();WiFi.begin(candidate.ssid,candidate.wifiPass);
  respond(202,"{\"ok\":true,\"wifiTest\":true}");return;
 }
 if(configStore.putBytes("config",&candidate,sizeof(candidate))!=sizeof(candidate)){respond(500,"{\"error\":\"storage\"}");return;}
 note(Event::Config);respond(200,"{\"ok\":true,\"reboot\":true}");rebootPending=true;rebootAt=millis()+2000;
}
void rootPage(){if(!auth())return;web.sendHeader("Cache-Control","no-store");web.send_P(200,"text/html; charset=utf-8",UI);}
void routes(){
 const char* keys[]={"X-WC-CSRF"};web.collectHeaders(keys,1);
 web.on("/",HTTP_GET,rootPage);
 web.on("/ui/bootstrap",HTTP_GET,[]{if(auth()){cJSON* j=cJSON_CreateObject();JS(j,"token",csrf.c_str());JS(j,"name",deviceName.c_str());JB(j,"setup",setupMode);respond(200,jsonText(j));}});
 web.on("/ui/state",HTTP_GET,[]{if(auth())respond(200,stateJson());});
 web.on("/ui/settings",HTTP_GET,[]{if(auth())respond(200,configJson());});
 web.on("/ui/settings",HTTP_POST,saveConfig);
 web.on("/ui/log",HTTP_GET,[]{if(auth())respond(200,logJson());});
 web.on("/ui/wifi",HTTP_GET,[]{if(!auth())return;cJSON* j=cJSON_CreateObject();JS(j,"status",setupResult.c_str());JS(j,"ip",WiFi.localIP().toString().c_str());respond(200,jsonText(j));});
 web.on("/ui/scan",HTTP_GET,[]{if(!auth())return;int n=WiFi.scanComplete();cJSON* a=cJSON_CreateArray();if(n==WIFI_SCAN_FAILED){WiFi.scanNetworks(true);}else if(n>=0){for(int i=0;i<n;i++){auto j=cJSON_CreateObject();JS(j,"ssid",WiFi.SSID(i).c_str());JN(j,"rssi",WiFi.RSSI(i));cJSON_AddItemToArray(a,j);}WiFi.scanDelete();}respond(200,jsonText(a));});
 web.on("/ui/command",HTTP_POST,[]{if(!mutation())return;String v=web.arg("plain");bool ok=false;if(v=="start")ok=sendCommand(Cmd::Start);else if(v=="stop")ok=sendCommand(Cmd::Stop);else if(v=="reset")ok=sendCommand(Cmd::Reset);else if(v=="testMqtt"){printerTestWanted=true;ok=true;}else if(v=="clearStats")ok=sendCommand(Cmd::ClearStats);else if(v=="reboot"){stopForService();rebootPending=true;rebootAt=millis()+1000;ok=true;}respond(ok?202:400,ok?"{\"ok\":true}":"{\"error\":\"command\"}");});
 web.on("/ui/update",HTTP_POST,[]{
  if(!mutation())return;respond(otaOK?200:400,otaOK?"{\"ok\":true}":"{\"error\":\"update\"}");if(otaOK){rebootPending=true;rebootAt=millis()+2000;}
 },[]{
  HTTPUpload& u=web.upload();
  if(u.status==UPLOAD_FILE_START){otaOK=false;if(!mutation()||conf.settings.enabled||setupMode||rebootPending)return;stopForService();if(motorOn)return;otaOK=Update.begin(UPDATE_SIZE_UNKNOWN,U_FLASH);}
  else if(u.status==UPLOAD_FILE_WRITE&&otaOK){if(Update.write(u.buf,u.currentSize)!=u.currentSize){Update.abort();otaOK=false;}}
  else if(u.status==UPLOAD_FILE_END&&otaOK){otaOK=Update.end(true);}
  else if(u.status==UPLOAD_FILE_ABORTED){Update.abort();otaOK=false;}
 });
 web.onNotFound([](){if(setupMode&&web.method()==HTTP_GET){web.sendHeader("Location","http://192.168.4.1/");web.send(302,"text/plain","");}else web.send(404,"text/plain","404");});
 web.begin();
}
void startPortal(){
 stopForService();if(teleMQ&&teleMQ->connected())publish(teleMQ,base+"/availability","offline",true);if(printerMQ)printerMQ->stop();if(teleMQ&&teleMQ!=printerMQ)teleMQ->stop();setupMode=true;WiFi.mode(WIFI_AP_STA);WiFi.softAPConfig(IPAddress(192,168,4,1),IPAddress(192,168,4,1),IPAddress(255,255,255,0));WiFi.softAP(deviceName.c_str());dns.start(53,"*",WiFi.softAPIP());setupResult="ready";
}
void networkTick(){
 uint32_t n=millis();
 if(portalWanted.exchange(false)&&!setupMode)startPortal();
 wifiUp=WiFi.status()==WL_CONNECTED;
 if(setupMode)dns.processNextRequest();
 web.handleClient();
 if(rebootPending&&due(n,rebootAt)){stopForService();ESP.restart();}
 if(setupConnecting){
  if(WiFi.status()==WL_CONNECTED&&WiFi.SSID()==candidate.ssid){
   if(configStore.putBytes("config",&candidate,sizeof(candidate))==sizeof(candidate)){setupResult="success";Serial.println(WiFi.localIP());note(Event::Config);rebootPending=true;rebootAt=n+10000;}
   else setupResult="storage";
   setupConnecting=false;
  }else if(elapsed(n,setupAt,25000)){setupResult="failed";setupConnecting=false;}
 }
 if(setupMode||rebootPending)return;
 if(!wifiUp){
  if(lastPrinterLink){Msg m{};m.type=Msg::Link;m.a=0;if(sendInput(m))lastPrinterLink=false;if(transaction.active)note(transaction.resume?Event::ResumeFailed:Event::PauseFailed);transaction.active=false;currentFresh=false;currentJob="";}
  if(elapsed(n,wifiTry,15000)){wifiTry=n;WiFi.reconnect();}
  return;
 }
 if(printerMQ){
  if(!printerMQ->connected()&&elapsed(n,reconnect1,5000)){reconnect1=n;connectMqtt(printerMQ,conf.printer,true,teleMQ==printerMQ);}
  bool up=printerMQ->connected();if(up!=lastPrinterLink){Msg m{};m.type=Msg::Link;m.a=up;if(sendInput(m))lastPrinterLink=up;if(!up){currentFresh=false;currentJob="";if(transaction.active)note(transaction.resume?Event::ResumeFailed:Event::PauseFailed);transaction.active=false;}}
  if(up){printerMQ->poll();if(printerTestWanted.exchange(false)||(!currentFresh&&elapsed(n,fullRequestAt,15000))){fullRequestAt=n;publish(printerMQ,requestTopic,"{\"pushing\":{\"sequence_id\":\"0\",\"command\":\"pushall\",\"version\":1,\"push_target\":1}}");}}
 }
 if(teleMQ&&teleMQ!=printerMQ){
  if(!teleMQ->connected()&&elapsed(n,reconnect2,5000)){reconnect2=n;connectMqtt(teleMQ,conf.telemetry,false,true);}
  if(teleMQ->connected())teleMQ->poll();
 }
 if(currentFresh&&elapsed(n,currentReport,uint32_t(conf.settings.freshnessSec)*1000)){currentFresh=false;currentJob="";currentPrint=wc::Print::Unknown;}
 handleRequest();transactionCheck();
 if(elapsed(n,lastPublish,2000)){lastPublish=n;publishState();}
}
void setup(){
 // Boot safe outputs before any serial, networking or storage operation.
 pinMode(IN1,OUTPUT);digitalWrite(IN1,LOW);pinMode(IN2,OUTPUT);digitalWrite(IN2,LOW);
 ledcSetup(CH1,18000,8);ledcSetup(CH2,18000,8);ledcWrite(CH1,0);ledcWrite(CH2,0);ledcAttachPin(IN1,CH1);ledcAttachPin(IN2,CH2);safeMotor();
 Serial.begin(115200);pinMode(IR_RX,INPUT);analogReadResolution(12);analogSetPinAttenuation(IR_RX,ADC_11db);pinMode(IR_TX,OUTPUT);digitalWrite(IR_TX,LOW);
 pinMode(ENC_A,INPUT_PULLUP);pinMode(ENC_B,INPUT_PULLUP);attachInterrupt(digitalPinToInterrupt(ENC_A),encoder,CHANGE);attachInterrupt(digitalPinToInterrupt(ENC_B),encoder,CHANGE);
 pinMode(BTN,INPUT_PULLUP);ledcSetup(CHR,1000,8);ledcSetup(CHG,1000,8);ledcSetup(CHB,1000,8);ledcAttachPin(RED,CHR);ledcAttachPin(GREEN,CHG);ledcAttachPin(BLUE,CHB);color(0,0,255);
 bool storage=configStore.begin("wccfg",false,"wcnvs")&&store.begin("wcstate",false,"wcnvs")&&logs.begin("wclog",false,"wcnvs");
 if(!storage)persistOK=false;
 if(configStore.getBytesLength("config")==sizeof(conf)){configStore.getBytes("config",&conf,sizeof(conf));if(conf.magic!=Config{}.magic){conf=Config{};persistOK=false;}}
 else if(configStore.isKey("config"))persistOK=false;
 for(unsigned i=0;i<50;i++){char k[8];snprintf(k,sizeof(k),"e%02u",i);if(logs.getBytesLength(k)==sizeof(LogRow)){logs.getBytes(k,&ring[i],sizeof(LogRow));if(ring[i].seq>eventSeq)eventSeq=ring[i].seq;}}
 viewLock=xSemaphoreCreateMutex();logLock=xSemaphoreCreateMutex();inputQ=xQueueCreate(32,sizeof(Msg));outQ=xQueueCreate(4,sizeof(Request));
 if(!viewLock||!logLock||!inputQ||!outQ){safeMotor();while(true)delay(1000);}
 inhibit=!conf.ssid[0]||!persistOK;serialCommand=esp_random()&0x7fffffffu;
 char name[48];snprintf(name,sizeof(name),"Zolee-WasteCollector-%04X",unsigned(ESP.getEfuseMac()&0xffff));deviceName=name;csrf=String(esp_random(),HEX)+String(esp_random(),HEX);
 esp_task_wdt_init(5,true);
 if(xTaskCreatePinnedToCore(control,"collector",8192,nullptr,4,nullptr,0)!=pdPASS){safeMotor();while(true)delay(1000);}
 while(!controlReady)delay(10);
 WiFi.persistent(false);WiFi.setAutoReconnect(true);WiFi.setHostname("zolee-wastecollector");
 if(!conf.ssid[0])startPortal();else {WiFi.mode(WIFI_STA);WiFi.begin(conf.ssid,conf.wifiPass);}
 configTzTime("CET-1CEST,M3.5.0,M10.5.0/3","pool.ntp.org","time.nist.gov");
 MDNS.begin("zolee-wastecollector");MDNS.addService("http","tcp",80);
 establishTopics();routes();
}
void loop(){networkTick();delay(5);}
