#include "logic.hpp"
#include <cassert>
#include <cstdio>
#include <vector>
using namespace wc;
struct Fake:Hooks{
 Saved stored;bool active=false,writeOK=true;int pauses=0,resumes=0;std::vector<Event> events;
 bool save(const Saved& s)override{if(!writeOK)return false;stored=s;return true;}
 void drive(bool v)override{active=v;}
 void log(Event e,int32_t,int32_t)override{events.push_back(e);}
 void pause()override{pauses++;}
 void resume()override{resumes++;}
};
Settings config(){Settings c;c.enabled=true;c.calibrated=true;c.stallMs=500;c.minEdges=1;c.runSec=2;return c;}
void clear(Logic& l,uint32_t n=2100){l.optical(n,true,false,0,600);}
void cover(Logic& l,uint32_t n){l.optical(n,true,true,0,0);l.optical(n+60,true,true,0,0);}
void uncover(Logic& l,uint32_t n){l.optical(n,true,false,0,600);l.optical(n+60,true,false,0,600);}
void run(Logic& l,uint32_t from,uint32_t until,uint32_t base=0){for(uint32_t n=from;n<=until;n+=100)l.tick(n,base+(n-from)/10+1);}
int main(){
 {Fake f;Logic l(f);auto c=config();l.boot(c,Saved{},0);assert(!f.active);clear(l);l.command(Cmd::Button,2101,0,true);assert(f.active&&f.stored.wasRunning);run(l,2200,4200);assert(!f.active&&l.saved.completed==1&&!f.stored.wasRunning);}
 {Fake f;Logic l(f);l.boot(config(),Saved{},0);clear(l);cover(l,2200);assert(f.active&&l.saved.optical==1);l.tick(2760,0);assert(!f.active&&l.saved.fault==Fault::Stall);l.command(Cmd::Reset,2800,0,true);assert(l.saved.fault==Fault::Stall);uncover(l,2900);l.command(Cmd::Reset,3000,0,true);assert(l.saved.fault==Fault::None&&!f.active);}
 {Fake f;Logic l(f);auto c=config();c.blockSec=1;c.retrySec=1;c.retries=3;l.boot(c,Saved{},0);clear(l);cover(l,2200);run(l,2300,4300);run(l,4400,5400,250);run(l,5500,7500,400);run(l,7600,8500,650);run(l,8600,10600,800);run(l,10700,12000,1100);assert(l.saved.starts==3&&l.saved.fault==Fault::Congestion&&!f.active);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;c.pause=true;c.resume=true;c.delaySec=1;l.boot(c,Saved{},0);clear(l);l.link(2100,true);l.report(2100,Print::Running,0,"job-A");assert(!l.pending);l.report(2200,Print::Running,255,"job-A");assert(l.saved.tray==0);l.report(2300,Print::Running,1,"job-A");assert(l.pending&&l.saved.changes==1);l.tick(3299,0);assert(!f.active);l.tick(3300,0);assert(f.active);l.tick(3801,0);assert(f.pauses==1&&l.saved.fault==Fault::Stall);l.report(3900,Print::Paused,1,"job-A");l.confirmPause("job-A");assert(f.stored.pauseOwned);auto saved=f.stored;Fake f2;Logic l2(f2);l2.boot(c,saved,0);clear(l2);l2.link(2200,true);l2.report(2200,Print::Paused,1,"job-A");l2.command(Cmd::Button,2300,0,true);assert(f2.resumes==1&&!f2.active&&l2.saved.fault==Fault::None);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;c.pause=true;c.resume=true;Saved s;s.fault=Fault::Stall;s.pauseOwned=true;strcpy(s.job,"old");strcpy(s.pausedJob,"old");l.boot(c,s,0);clear(l);l.link(2101,true);l.report(2200,Print::Paused,3,"new");l.command(Cmd::Button,2300,0,true);assert(f.resumes==0&&l.saved.fault==Fault::None);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;c.pause=true;c.resume=true;Saved s;s.fault=Fault::Stall;s.pauseOwned=true;strcpy(s.job,"job");strcpy(s.pausedJob,"job");l.boot(c,s,0);clear(l);l.link(2101,true);l.report(2200,Print::Paused,3,"job");l.command(Cmd::Reset,2300,0,false);assert(f.resumes==0);}
 {Fake f;Logic l(f);Saved s;s.wasRunning=true;l.boot(config(),s,0);clear(l);assert(l.saved.fault==Fault::Interrupted&&!f.active);l.command(Cmd::Start,2200,0);assert(!f.active);}
 {Fake f;Logic l(f);l.boot(config(),Saved{},0);clear(l);f.writeOK=false;l.command(Cmd::Start,2200,0);assert(!f.active&&l.saved.fault==Fault::Storage);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;c.fallback=false;l.boot(c,Saved{},0);clear(l);l.command(Cmd::Start,2200,0);assert(!f.active);l.link(2300,true);l.report(2300,Print::Running,1,"x");l.command(Cmd::Start,2400,0);assert(f.active);l.link(2500,false);assert(!f.active);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;c.fallback=true;l.boot(c,Saved{},0);clear(l);cover(l,2400);assert(f.active);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;c.delaySec=1;Saved s;s.pending=true;strcpy(s.job,"job");l.boot(c,s,0);clear(l);assert(!f.active);l.link(2200,true);l.report(2200,Print::Running,1,"job");assert(l.pending);l.tick(3200,0);assert(f.active);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;l.boot(c,Saved{},0);clear(l);l.link(2100,true);l.report(2100,Print::Running,0,"x");l.report(2200,Print::Running,1,"x");assert(l.pending);cover(l,2300);assert(f.active&&!l.pending);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;c.finish=true;l.boot(c,Saved{},0);clear(l);l.link(2100,true);l.report(2100,Print::Running,0,"x");l.report(2200,Print::Finished,0,"x");l.tick(2200,0);assert(f.active&&l.cause==Cause::Finish);}
 {assert(elapsed(5,UINT32_MAX-5,10));assert(due(5,UINT32_MAX));}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Bridge;l.boot(c,Saved{},0);clear(l);l.link(2100,true);l.report(2100,Print::Running,0,"job");l.link(2200,false);l.link(2300,true);l.report(2300,Print::Running,-1,"job");l.report(2400,Print::Unknown,2,"job");assert(!l.pending&&l.saved.changes==0);l.report(2500,Print::Unknown,3,"job");assert(l.pending&&l.saved.changes==1);}
 {Fake f;Logic l(f);auto c=config();c.mode=Mode::Direct;c.pause=true;c.resume=true;Saved s;s.fault=Fault::Stall;strcpy(s.job,"job");l.boot(c,s,0);clear(l);l.link(2100,true);l.report(2200,Print::Paused,0,"job");l.command(Cmd::Button,2300,0,true);assert(f.resumes==0);}
 puts("16 controller scenarios PASS");
}
