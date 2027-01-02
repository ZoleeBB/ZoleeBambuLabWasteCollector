import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
source=(Path(__file__).resolve().parents[1]/'include/ui.hpp').read_text()
html=source.split('R"WCUI(',1)[1].split(')WCUI";',1)[0]
cfg=dict(mode="bridge",setup=False,ssid="Test",serial="",report="bambu/p1s/report",request="bambu/p1s/request",prefix="zolee/wastecollector",remote=True,extraBroker=False,printer=dict(host="192.168.0.10",port=1883,user="",tls=False,insecure=False,ca=""),telemetry=dict(host="",port=1883,user="",tls=False,insecure=False,ca=""),runSec=10,delaySec=90,retrySec=2,pwm=65,stallMs=500,minEdges=2,pulsesPerRev=0,periodicSec=0,brightness=60,finish=True,fallback=True,pause=False,resume=False,retries=3,freshnessSec=30,finishMin=10,threshold=300,hysteresis=50,filterMs=50,blockSec=5,enabled=False,calibrated=False)
data=dict(version="0.1.0",printer="RUNNING",fault="NONE",motor=False,blocked=False,sensorValid=True,fresh=True,pending=True,telemetry=True,delta=800,off=2000,on=1200,edges=100,rpm=0,starts=2,completed=2,optical=2,changes=3,faults=0,motorSec=20,uptime=100,ip="192.168.0.12")
errors=[];posted=[]
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,args=["--no-sandbox"],executable_path=os.environ.get("CHROMIUM_EXECUTABLE"))
 page=browser.new_page(viewport={"width":390,"height":844})
 page.on("pageerror",lambda e: errors.append(str(e)))
 def route(r):
  path=r.request.url.split("wc.local",1)[1]
  if path=="/":return r.fulfill(status=200,content_type="text/html",body=html)
  if path=="/ui/settings" and r.request.method=="POST":posted.append(r.request.post_data_json);return r.fulfill(json={"ok":True})
  result={"/ui/bootstrap":{"token":"test","name":"test","setup":False},"/ui/settings":cfg,"/ui/state":data,"/ui/log":[dict(seq=2,uptime=12,epoch=0,event=5,a=0,b=0),dict(seq=1,uptime=10,epoch=0,event=4,a=0,b=0)]}.get(path,{"ok":True})
  return r.fulfill(json=result)
 page.route("http://wc.local/**",route)
 page.goto("http://wc.local/")
 page.get_by_role("heading",name="Áttekintés").wait_for()
 page.get_by_text("Nyomtatás",exact=True).wait_for()
 support=page.locator("#development-support")
 assert support.is_visible()
 assert support.get_by_role("heading",name="A fejlesztés támogatása").is_visible()
 assert support.get_by_role("link",name="Támogatás: Revolut.me – új lapon nyílik meg").get_attribute("href")=="https://revolut.me/zoleebb"
 assert support.get_by_role("link",name="Támogatás: Ko-fi – új lapon nyílik meg").get_attribute("href")=="https://ko-fi.com/E1H8299KGN"
 assert support.locator("img").get_attribute("src").startswith("data:image/png;base64,")
 page.wait_for_function("document.querySelector('#development-support img').complete && document.querySelector('#development-support img').naturalWidth > 0")
 page.locator("#en").click();page.get_by_role("heading",name="Overview").wait_for()
 assert support.get_by_role("heading",name="Support development").is_visible()
 assert support.get_by_role("link",name="Support: Ko-fi – opens in a new tab").is_visible()
 assert support.get_by_role("link",name="Support: Revolut.me – opens in a new tab").is_visible()
 page.set_viewport_size({"width":1280,"height":800})
 assert support.is_visible() and page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
 page.set_viewport_size({"width":390,"height":844})
 page.locator("nav [data-tab=motor]").click()
 assert page.locator("#resume").is_disabled()
 page.locator("#pause").check()
 assert not page.locator("#resume").is_disabled()
 page.locator("#resume").check()
 page.locator("#pause").uncheck()
 assert page.locator("#resume").is_disabled() and not page.locator("#resume").is_checked()
 page.locator("nav [data-tab=mqtt]").click()
 page.locator("#mode").select_option("direct")
 assert page.locator('[id="printer.port"]').input_value()=="8883"
 assert page.locator('[id="printer.insecure"]').is_checked()
 assert page.locator('[id="printer.user"]').input_value()=="bblp"
 assert page.locator("#serial").is_visible()
 assert not page.locator("#report").is_visible()
 for tab in ["overview","wifi","mqtt","motor","sensor","log","system"]:
  page.locator(f"nav [data-tab={tab}]").click()
  assert support.is_visible(),tab
  assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"),tab
 page.locator("nav [data-tab=log]").click()
 page.wait_for_selector('.log-row[data-seq="2"]')
 assert page.locator(".log-row").first.get_attribute("data-seq") == "1"
 assert page.locator(".log-row").last.get_attribute("data-seq") == "2"
 page.locator("nav [data-tab=motor]").click()
 page.locator("#save").click();page.get_by_text("Saved; restarting.",exact=True).wait_for()
 assert posted and posted[-1]["resume"] is False
 assert not errors,errors
 browser.close()
print("UI mobile mock: navigation, language, TLS defaults, conditional resume, save payload, bilingual support card, unchanged donation links, no overflow/JS errors PASS")
