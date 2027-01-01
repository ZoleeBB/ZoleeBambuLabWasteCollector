#pragma once
#include <stdint.h>
#include <string.h>
namespace wc {
enum class Mode : uint8_t { Local, Direct, Bridge };
enum class Print : uint8_t { Unknown, Idle, Running, Paused, Finished, Failed };
enum class Fault : uint8_t { None, Stall, Congestion, Sensor, Interrupted, Storage };
enum class Cause : uint8_t { None, Manual, Optical, Filament, Finish, Retry, Periodic };
enum class Cmd : uint8_t { Start, Stop, Reset, Button, Portal, Inhibit, ClearStats };
enum class Event : uint8_t { Boot, Start, Stop, Complete, Block, Clear, Fault, Reset, Filament, PrintState, Link, PauseSent, PauseConfirmed, PauseFailed, ResumeSent, ResumeConfirmed, ResumeFailed, SensorInvalid, Config, Interrupted, Portal, CommandRejected };
inline bool elapsed(uint32_t now,uint32_t since,uint32_t duration){return uint32_t(now-since)>=duration;}
inline bool due(uint32_t now,uint32_t target){return int32_t(now-target)>=0;}
struct Settings {
 Mode mode=Mode::Local;
 bool enabled=false, calibrated=false, pause=false, resume=false, finish=true, fallback=true, reverse=false;
 uint16_t runSec=10, delaySec=90, filterMs=50, blockSec=5, retrySec=2, stallMs=500, freshnessSec=30, finishMin=10, periodicSec=0;
 uint8_t retries=3, pwm=65, brightness=60;
 uint16_t threshold=300, hysteresis=50, minEdges=2, pulsesPerRev=0;
};
struct Saved {
 uint32_t magic=0x57430103, starts=0, completed=0, optical=0, changes=0, faults=0, motorSec=0;
 Fault fault=Fault::None; bool wasRunning=false, pending=false, pauseOwned=false;
 Print lastPrint=Print::Unknown; int16_t tray=-1;
 char job[80]={}, pausedJob[80]={};
};
struct Hooks {
 virtual bool save(const Saved&)=0;
 virtual void drive(bool)=0;
 virtual void log(Event,int32_t=0,int32_t=0)=0;
 virtual void pause()=0;
 virtual void resume()=0;
 virtual ~Hooks()=default;
};
struct Logic {
 Settings cfg; Saved saved; Hooks& h;
 bool running=false, blocked=false, valid=false, observed=false, online=false, pending=false, inhibited=false, suppressed=false;
 bool haveRaw=false, raw=false, freshSession=false, recoveryPending=false, trayBaseline=false;
 uint8_t attempts=0; Cause cause=Cause::None; Print printer=Print::Unknown;
 uint32_t bootAt=0, runAt=0, lastWindow=0, lastEdges=0, rawAt=0, blockAt=0, retryAt=0, pendingAt=0, lastReport=0, finishAt=0, activityAt=0, pinkAt=0;
 bool pink=false;
 Logic(Hooks& hooks):h(hooks){}
 bool persist(){
  if(h.save(saved)) return true;
  h.drive(false); running=false; saved.wasRunning=false; saved.fault=Fault::Storage; inhibited=true; h.log(Event::Fault,int(Fault::Storage)); return false;
 }
 void boot(const Settings& s,const Saved& p,uint32_t n){
  cfg=s;saved=p;bootAt=activityAt=n; h.drive(false);
  if(saved.wasRunning){saved.wasRunning=false;saved.fault=Fault::Interrupted;saved.faults++;h.log(Event::Interrupted);}
  // Never run an old motor request on boot based on stale state.
  recoveryPending=saved.pending&&saved.job[0]&&saved.fault==Fault::None&&cfg.mode!=Mode::Local;pending=false;saved.pending=recoveryPending;
  if(!cfg.pause){saved.pauseOwned=false;saved.pausedJob[0]=0;}
  persist();h.log(Event::Boot,int(saved.fault));
 }
 bool fresh(uint32_t n)const{return online&&freshSession&&!elapsed(n,lastReport,uint32_t(cfg.freshnessSec)*1000);}
 bool ready(uint32_t n)const{return cfg.enabled&&cfg.calibrated&&observed&&valid&&!inhibited&&elapsed(n,bootAt,2000)&&saved.fault==Fault::None&&(cfg.mode==Mode::Local||fresh(n)||cfg.fallback);}
 void cancelPending(){if(pending||saved.pending||recoveryPending){pending=false;recoveryPending=false;saved.pending=false;persist();}}
 void start(uint32_t n,Cause why,uint32_t edges){
  if(running||!ready(n))return;
  pending=false;recoveryPending=false;saved.pending=false;saved.wasRunning=true;saved.starts++;
  if(!persist())return;
  running=true;cause=why;runAt=lastWindow=n;lastEdges=edges;activityAt=n;
  if(blocked) attempts++;
  h.drive(true);h.log(Event::Start,int(why),cfg.runSec);
 }
 void stop(uint32_t n,bool done){
  h.drive(false);
  if(!running)return;
  running=false;saved.wasRunning=false;saved.motorSec+=uint32_t(n-runAt)/1000;
  if(done)saved.completed++;
  persist();h.log(done?Event::Complete:Event::Stop,int(cause),uint32_t(n-runAt)/1000);
  retryAt=n+uint32_t(cfg.retrySec)*1000;activityAt=n;cause=Cause::None;
 }
 void fail(uint32_t n,Fault f){
  if(saved.fault!=Fault::None)return;
  h.drive(false);if(running)saved.motorSec+=uint32_t(n-runAt)/1000;running=false;cause=Cause::None;saved.wasRunning=false;pending=false;recoveryPending=false;saved.pending=false;saved.fault=f;saved.faults++;
  saved.pauseOwned=false;saved.pausedJob[0]=0;
  if(!persist())return;
  h.log(Event::Fault,int(f));
  if(cfg.pause&&fresh(n)&&printer==Print::Running)h.pause();
 }
 void reset(uint32_t n,bool physical){
  if(saved.fault==Fault::None)return;
  if(saved.fault==Fault::Storage||!observed||!valid||blocked||raw||!cfg.calibrated){h.log(Event::CommandRejected,int(Cmd::Reset));return;}
  bool owned=physical&&cfg.pause&&cfg.resume&&saved.pauseOwned&&fresh(n)&&printer==Print::Paused&&saved.job[0]&&strcmp(saved.job,saved.pausedJob)==0;
  saved.fault=Fault::None;attempts=0;suppressed=false;saved.pauseOwned=false;saved.pausedJob[0]=0;
  if(!persist())return;
  h.log(Event::Reset);
  if(owned)h.resume();
 }
 void command(Cmd c,uint32_t n,uint32_t edges,bool physical=false){
  if(c==Cmd::Button){if(saved.fault!=Fault::None)reset(n,true);else if(running)command(Cmd::Stop,n,edges,true);else command(Cmd::Start,n,edges,true);return;}
  if(c==Cmd::Reset){reset(n,physical);return;}
  if(c==Cmd::Stop||c==Cmd::Inhibit||c==Cmd::Portal){
   stop(n,false);cancelPending();suppressed=blocked;activityAt=n;
   if(c!=Cmd::Stop)inhibited=true;
   return;
  }
  if(c==Cmd::Start){if(!ready(n)||running){h.log(Event::CommandRejected,int(c));return;} start(n,Cause::Manual,edges);}
  if(c==Cmd::ClearStats&&!running){saved.starts=saved.completed=saved.optical=saved.changes=saved.faults=saved.motorSec=0;persist();}
 }
 void optical(uint32_t n,bool ok,bool covered,uint32_t edges,int16_t delta){
  if(!ok){
   if(valid||!observed)h.log(Event::SensorInvalid,delta);
   valid=false;observed=true;haveRaw=false;
   if(cfg.enabled&&cfg.calibrated&&elapsed(n,bootAt,2000))fail(n,Fault::Sensor);
   return;
  }
  valid=true;observed=true;
  if(!haveRaw||raw!=covered){raw=covered;rawAt=n;haveRaw=true;}
  if(raw==blocked||!elapsed(n,rawAt,cfg.filterMs))return;
  blocked=raw;
  if(blocked){
   blockAt=rawAt;retryAt=n;attempts=0;suppressed=false;pink=true;pinkAt=n;saved.optical++;persist();h.log(Event::Block,delta);
   if(ready(n)&&!running)start(n,Cause::Optical,edges);
   else if(running){attempts=1;cancelPending();}
  }else{
   h.log(Event::Clear,uint32_t(n-blockAt),delta);attempts=0;suppressed=false;
  }
 }
 void link(uint32_t n,bool connected){
  if(online==connected)return;
  online=connected;freshSession=false;trayBaseline=false;printer=Print::Unknown;
  h.log(Event::Link,connected);
  if(!connected){stop(n,false);cancelPending();}
 }
 void report(uint32_t n,Print p,int tray,const char* job){
  if(cfg.mode==Mode::Local||!online)return;
  bool first=!freshSession||!fresh(n);freshSession=true;lastReport=n;
  bool changedJob=job&&job[0]&&strcmp(job,saved.job)!=0;
  if(changedJob){
   strncpy(saved.job,job,sizeof(saved.job)-1);saved.job[sizeof(saved.job)-1]=0;
   saved.pauseOwned=false;saved.pausedJob[0]=0;saved.tray=-1;trayBaseline=false;cancelPending();persist();
  }
  if(p!=Print::Unknown){
   Print old=printer;printer=p;
   if(p!=old){saved.lastPrint=p;activityAt=n;persist();h.log(Event::PrintState,int(p));}
   if(!first&&!changedJob&&p==Print::Finished&&old!=Print::Finished){finishAt=n;if(cfg.finish&&!running&&ready(n)){pending=true;saved.pending=true;pendingAt=n;persist();}}
   if(p==Print::Running&&old!=Print::Running){activityAt=n;}
   if(p==Print::Idle||p==Print::Failed)cancelPending();
   if(p==Print::Idle||p==Print::Failed||(p==Print::Running&&saved.pauseOwned)){if(saved.pauseOwned){saved.pauseOwned=false;saved.pausedJob[0]=0;persist();}}
  }
  if(recoveryPending&&job&&job[0]&&strcmp(job,saved.job)==0&&printer!=Print::Unknown){
   recoveryPending=false;
   if(printer==Print::Running||printer==Print::Finished){pending=true;pendingAt=n+uint32_t(cfg.delaySec)*1000;}else saved.pending=false;
   persist();
  }
  if(tray>=0&&tray!=255&&tray<=254){
   int old=saved.tray;saved.tray=tray;bool baseline=trayBaseline;trayBaseline=true;
   if(baseline&&!first&&!changedJob&&old>=0&&old!=tray&&printer==Print::Running){
    saved.changes++;h.log(Event::Filament,old,tray);
    if(!running&&!pending){pending=true;saved.pending=true;pendingAt=n+uint32_t(cfg.delaySec)*1000;}
   }
   if(old!=tray)persist();
  }
 }
 void confirmPause(const char* job){
  if(saved.fault==Fault::None||!job||!job[0]||strcmp(job,saved.job)!=0)return;
  saved.pauseOwned=true;strncpy(saved.pausedJob,job,sizeof(saved.pausedJob)-1);saved.pausedJob[sizeof(saved.pausedJob)-1]=0;persist();
 }
 void tick(uint32_t n,uint32_t edges){
  if(pink&&elapsed(n,pinkAt,180))pink=false;
  if(recoveryPending&&elapsed(n,bootAt,120000))cancelPending();
  if(online&&freshSession&&!fresh(n)){freshSession=false;trayBaseline=false;printer=Print::Unknown;stop(n,false);cancelPending();h.log(Event::Link,0);}
  if(running){
   if(inhibited||saved.fault!=Fault::None||!valid){stop(n,false);return;}
   if(elapsed(n,lastWindow,cfg.stallMs)){if(uint32_t(edges-lastEdges)<cfg.minEdges){fail(n,Fault::Stall);return;}lastWindow=n;lastEdges=edges;}
   if(elapsed(n,runAt,uint32_t(cfg.runSec)*1000))stop(n,true);
  }
  if(!running&&ready(n)){
   if(blocked&&!suppressed&&elapsed(n,blockAt,uint32_t(cfg.blockSec)*1000)&&due(n,retryAt)){
    if(attempts>=cfg.retries)fail(n,Fault::Congestion);
    else start(n,Cause::Retry,edges);
   }else if(pending&&due(n,pendingAt)&&fresh(n)){start(n,printer==Print::Finished?Cause::Finish:Cause::Filament,edges);}
   else if(cfg.periodicSec&&fresh(n)&&printer==Print::Running&&elapsed(n,activityAt,uint32_t(cfg.periodicSec)*1000))start(n,Cause::Periodic,edges);
  }
 }
};
}
