"""E0.1 reproducible electrical drawings (module/net-label schematics)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, Circle, FancyArrowPatch
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs'
INK='#142b3c'; MUTED='#506477'; POWER='#a62f36'; SIG='#17667b'; SAFE='#966117'; GND='#425368'; PALE='#f1f5f7'
def sheet(title, sub, footer, w=15, h=9):
    fig,ax=plt.subplots(figsize=(w,h))
    ax.set_xlim(0,150); ax.set_ylim(0,90); ax.axis('off'); fig.patch.set_facecolor('white')
    ax.text(3,87,title,fontsize=23,weight='bold',color=INK,va='top')
    ax.text(3,81.5,sub,fontsize=11,color=MUTED,va='top')
    ax.plot([3,147],[78,78],color='#c4d2dc',lw=1)
    ax.text(3,2,footer,fontsize=9,color=MUTED,va='bottom')
    fig.subplots_adjust(left=.015,right=.985,bottom=.025,top=.985)
    return fig,ax
def line(ax,points,c=INK,lw=1.6,style='-'):
    xs,ys=zip(*points); ax.plot(xs,ys,color=c,lw=lw,ls=style,solid_capstyle='round')
def label(ax,x,y,t,c=INK,fs=10,ha='center',va='center',weight='normal'):
    ax.text(x,y,t,color=c,fontsize=fs,ha=ha,va=va,weight=weight)
def box(ax,x,y,w,h,t,lines=(),edge=INK,fill='white',fs=10):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.15,rounding_size=0.9',edgecolor=edge,facecolor=fill,lw=1.5))
    label(ax,x+w/2,y+h-2.8,t,edge,fs+1,weight='bold')
    for i,ln in enumerate(lines): label(ax,x+w/2,y+h-5.8-i*2.7,ln,INK,fs)
def dot(ax,x,y,c=INK): ax.add_patch(Circle((x,y),.30,facecolor=c,edgecolor=c))
def tag(ax,x,y,t,c=INK,ha='left'):
    ax.text(x,y,t,fontsize=9.7,weight='bold',color=c,ha=ha,va='center',
            bbox=dict(boxstyle='round,pad=.22',fc='white',ec=c,lw=.9))
def sw(ax,x,y,t,desc='',c=SAFE,w=10):
    line(ax,[(x,y),(x+2,y)],c); line(ax,[(x+2,y),(x+w-2,y+2)],c)
    line(ax,[(x+w-2,y),(x+w,y)],c); dot(ax,x+2,y,c);dot(ax,x+w-2,y,c)
    label(ax,x+w/2,y+4.3,t,c,9.5,weight='bold')
    if desc: label(ax,x+w/2,y-2.4,desc,MUTED,8.5)
def ground(ax,x,y):
    line(ax,[(x,y),(x,y-1.6)],GND)
    for i,d in enumerate([2.1,1.4,.7]):line(ax,[(x-d,y-1.6-i*.65),(x+d,y-1.6-i*.65)],GND,1.1)
def res(ax,x,y,w,t,c=SIG):
    line(ax,[(x,y),(x+1,y)],c); ax.add_patch(Rectangle((x+1,y-1),w-2,2,facecolor='white',edgecolor=c,lw=1.3));line(ax,[(x+w-1,y),(x+w,y)],c)
    label(ax,x+w/2,y+2,t,c,9)
def save(fig,name): fig.savefig(OUT/name,dpi=160,facecolor='white');plt.close(fig)

# 1. power & interlock. Labeled nets separate circuits with actual switched paths.
fig,a=sheet('E0.1 / 1 · Tápellátás és hardveres retesz',
 '12 V DC · pozitív középérintkező  |  Monostabil DPDT relé, kézi élesítés  |  A rajz nyugalmi állapotot mutat',
 'E0.1 · PROTOTÍPUS  |  Azonos hálózatnevek összekötendők. Minden GND közös. A relé/kapcsolók pontos lábszáma: adatlap + mérés.')
box(a,4,62,18,12,'J1 · DC',('12 V / 3 A','5,5 × 2,1 mm'),POWER,PALE)
line(a,[(22,70),(28,70)],POWER); label(a,24,72,'+',POWER)
box(a,28,66.8,12,6.4,'F1',(),POWER);label(a,34,64.7,'2 A próba',MUTED,8.5)
line(a,[(40,70),(45,70)],POWER)
box(a,45,65,21,10,'D1 · SB560',('A → K (csík)',),POWER);line(a,[(66,70),(73,70)],POWER)
tag(a,73,70,'V12_F',POWER);line(a,[(13,62),(13,58)],GND);ground(a,13,58)
label(a,4,57,'0,5 mm² Cu',MUTED,9,ha='left')
# buck chain
tag(a,88,70,'V12_F',POWER);line(a,[(93,70),(103,70)],POWER)
box(a,103,63,21,13,'U1 · BUCK',('7–32 V → 5 V','MINI560-PRO'),POWER,PALE,9)
line(a,[(124,70),(127,70)],POWER);box(a,127,66,19,8,'D3 · 1N5819',('A → K',),POWER,fs=8.5)
tag(a,146,62,'U2 · 5V',POWER,ha='right');line(a,[(136.5,66),(136.5,62),(140.4,62)],POWER)
line(a,[(113.5,63),(113.5,58)],GND);ground(a,113.5,58);label(a,124,57,'U2 GND → GND',MUTED,9)
# guard chain across
label(a,4,52.4,'RETESZ / a burkolat benyomja a COM–NO érintkezőt (7 db sorosan)',SAFE,12,ha='left',weight='bold')
tag(a,4,46,'V12_F',POWER)
line(a,[(9.3,46),(19,46)],SAFE)
for i,(name,desc) in enumerate([('S1','első tető'),('S2','hátsó tető'),('S3','hajtás'),('S4','hátsó tengely'),('S5','lánczáró'),('S6','elektronika'),('S7','csúszda')]):
    x=19+i*16
    sw(a,x,46,name,desc,w=9)
    if i<6:line(a,[(x+9,46),(x+16,46)],SAFE)
line(a,[(124,46),(132,46)],SAFE);tag(a,132,46,'G12',SAFE)
# latch
tag(a,4,31,'G12',SAFE); line(a,[(7.7,31),(20,31),(20,36),(25,36)],SAFE);line(a,[(20,31),(20,27),(25,27)],SAFE)
sw(a,25,36,'S8 · ARM',w=17);sw(a,25,27,'K1A · NO','öntartás',w=17)
line(a,[(42,36),(47,36),(47,31),(55,31)],SAFE);line(a,[(42,27),(47,27),(47,31)],SAFE);dot(a,47,31,SAFE);dot(a,20,31,SAFE)
box(a,55,26,17,10,'K1 tekercs',('12 V DC',),SAFE);line(a,[(63.5,26),(63.5,20)],GND);ground(a,63.5,20)
tag(a,48,33.6,'K_COIL',SAFE,ha='center')
label(a,46,19,'D2 1N5819: K → K_COIL, A → GND',MUTED,9,ha='center')
# motor relay and driver branch
tag(a,79,31,'V12_F',POWER);line(a,[(84.5,31),(94,31)],POWER);sw(a,94,31,'K1B · NO',w=15,c=POWER)
line(a,[(109,31),(113,31)],POWER);tag(a,113,31,'VM',POWER)
line(a,[(116.8,31),(125,31)],POWER)
box(a,125,24,21,14,'U3 · DRV8871',('VM / GND','OUT1 / OUT2 → M1'),POWER,PALE,9)
line(a,[(136,24),(136,20)],GND);ground(a,136,20)
# bottom shunt net labels explicit
for x,net,txt in [(4,'V12_F','C1 470 µF / 35 V + C3 100 nF\nTVS1 P6SMBJ15A (K → sín)'),(76,'VM','C2 470 µF / 35 V + C4 100 nF\nTVS2 P6SMBJ15A (K → sín) + R1 1 kΩ')]:
    tag(a,x,12,net,POWER)
    box(a,x+16,6.2,52,10.5,'Párhuzamos elemek',(txt.split('\n')[0],txt.split('\n')[1]),POWER,PALE,8.3)
    line(a,[(x+(5.2 if net=='V12_F' else 3.1),12),(x+16,12)],POWER);label(a,x+42,5,'mindegyik másik vége GND  ·  elektrolit + a sínen',MUTED,8)
save(fig,'electronics-power.png')

# 2. Net-label module wiring: explicit connections and resistor paths.
fig,a=sheet('E0.1 / 2 · ESP32-S3, hajtás és optikai kapu',
 'A D-jelölés a XIAO panel felirata. 3V3 = 3,3 V logika, minden GND közös. A motor 12 V-os ága az 1. rajzon.',
 'E0.1 · PROTOTÍPUS  |  A hatpólusú motor kábel sorrendjét nem közli a forgalmazó: funkció alapján azonosítsd. C5–C8: 100 nF / 50 V.')
# central XIAO pin table
a.add_patch(FancyBboxPatch((4,9),36,65,boxstyle='round,pad=.2,rounding_size=1',fc=PALE,ec=INK,lw=1.6))
label(a,22,70.6,'U2 · XIAO ESP32-S3',INK,13,weight='bold')
pins=[('5V','D3 katód → 5V'),('GND','GND'),('3V3','3,3 V kimenet'),('D0 / GPIO1','IR_RX_ADC'),('D1 / GPIO2','IR_TX'),('D2 / GPIO3','NINCS BEKÖTVE'),('D3 / GPIO4','ENC_A'),('D4 / GPIO5','ENC_B'),('D5 / GPIO6','VM_PRESENT_N'),('D6 / GPIO43','RGB_R'),('D7 / GPIO44','RGB_G'),('D8 / GPIO7','MOTOR_IN1'),('D9 / GPIO8','MOTOR_IN2'),('D10 / GPIO9','RGB_B')]
for i,(p,n) in enumerate(pins):
    y=65.7-i*3.85
    if i%2==0:a.add_patch(Rectangle((5,y-1.7),34,3.55,fc='white',ec='none'))
    label(a,6.5,y,p,INK,9,ha='left',weight='bold');label(a,38,y,n,SIG,8.5,ha='right')
# driver block
box(a,46,53,49,21,'U3 · DRV8871 modul',('VM → VM, GND → GND','MOTOR_IN1 → R8 1 kΩ → IN1','MOTOR_IN2 → R9 1 kΩ → IN2','R10/R11 10 kΩ: IN1/IN2 → GND','OUT1 / OUT2 → motor (C5 párhuzamos)'),POWER,PALE,9)
# encoder
box(a,101,53,45,21,'M1 · beépített enkóder',('VCC → 3V3, GND → GND','C6: VCC ↔ GND','A → R6 1 kΩ → ENC_A','B → R7 1 kΩ → ENC_B','R12/R13: 10 kΩ az A/B jelektől 3V3-ra'),SIG,PALE,9)
# opto actual circuit
box(a,46,30,49,20,'U4 · PC817 / LTV817',(),SAFE,'white')
tag(a,48,42,'VM',POWER);line(a,[(51.7,42),(57,42)],POWER);res(a,57,42,12,'R2 2,2 kΩ',POWER)
box(a,69,34,11,11,'U4',('1 A / 2 K','4 C / 3 E'),SAFE,fs=7.6)
line(a,[(74.5,34),(74.5,32.4)],GND);label(a,74.5,31,'2,3 → GND',MUTED,8)
tag(a,93,42,'D5',SIG,ha='right');line(a,[(80,42),(90,42)],SIG)
label(a,87,37,'R3 10 kΩ\n4 → 3V3',SIG,8.7)
# optics
box(a,101,30,45,20,'IR kapu · TX',('D1 / IR_TX → R4 220 Ω → LED A','TSAL6100 LED K → GND','940 nm, apertúrázott fénysugár','A → K: azonosítsd diódateszttel'),SIG,PALE,9)
box(a,46,9,49,18,'IR kapu · RX',('3V3 → R5 47 kΩ → RX_C (kollektor)','IRR940-5F emitter → GND','RX_C → R14 100 kΩ → GND','RX_C → R15 1 kΩ → D0; C7 D0 ↔ GND'),SIG,PALE,9)
box(a,101,9,45,18,'Előlapi RGB LED',('D6 → R16 220 Ω → R anód','D7 → R17 220 Ω → G anód','D10 → R18 220 Ω → B anód','közös katód → GND; C8: 3V3 ↔ GND'),SIG,PALE,9)
save(fig,'electronics-signals.png')

# 3. Top-view conceptual mounting and harness routes
fig,a=sheet('E0.1 / 3 · Elrendezés és szerelési vázlat',
 'Felülnézeti elhelyezési koncepció · nem furatsablon és nem méretarányos · a meglévő csúszda változatlan',
 'E0.1 · A 94 × 67 mm PCB-tartó, a modulmagasság és valamennyi mikrokapcsoló tartója a kézhez kapott alkatrészekkel még ellenőrizendő.')
# printer and chute
box(a,5,14,30,54,'Bambu Lab P1S',(),INK,PALE,10.5)
label(a,20,15.8,'ELÖL (nyomtató)',MUTED,9)
a.add_patch(Rectangle((39,14),103,54,fc='#f5f7f8',ec=INK,lw=2))
# belt
a.add_patch(Rectangle((45,19),70,44,fc='#b5dbd5',ec=SIG,lw=1.3))
for y in range(22,62,5):line(a,[(45,y),(115,y)],'#87beb9',.7)
label(a,80,40,'180 mm széles futószalag',SIG,13,weight='bold')
a.add_patch(FancyArrowPatch((80,34),(80,23),arrowstyle='-|>',mutation_scale=20,color=SIG,lw=2.3))
label(a,80,20.8,'hulladék előre',SIG,9)
# chute on printer side near rear
a.add_patch(FancyBboxPatch((8,68),41,9,boxstyle='round,pad=.15,rounding_size=2',fc='#f1cf94',ec=SAFE,lw=1.5))
label(a,28,72.5,'meglévő csúszda',SAFE,10,weight='bold')
a.add_patch(FancyBboxPatch((40,60),20,8,boxstyle='round,pad=.12,rounding_size=1.2',fc='#fff3ce',ec=SAFE,lw=1.3))
label(a,50,65.3,'fogadó adapter',SAFE,8.5,weight='bold');label(a,50,62.2,'RX / TX',SAFE,8)
# exterior bay
a.add_patch(Rectangle((119,17),20,48,fc='white',ec=INK,lw=1.2))
label(a,129,62.6,'külső tér',INK,10,weight='bold')
box(a,120.5,49,17,10.5,'J1 · F1',('DC + biztosíték',),POWER,fs=8)
box(a,120.5,37,17,10.5,'K1 / U1',('relé + buck',),POWER,fs=8)
box(a,120.5,25,17,10.5,'U2 / U4',('XIAO + optó',),SIG,fs=8)
box(a,120.5,18,17,5.5,'U3',(),POWER,fs=8)
box(a,96,12,21,7,'M1 motor',(),POWER,fs=8.5)
# arm button / rgb
box(a,42,8,33,7,'S8 ARM  ·  RGB',(),SAFE,fs=9)
# wiring routes around perimeter
line(a,[(137,49),(137,19),(117,19),(117,15.5)],POWER,2.4)
line(a,[(121,29),(117,29),(117,66),(60,66)],SIG,2.1)
line(a,[(121,28),(118,28),(118,10.8),(75,10.8)],SIG,2.1)
# switch markers with key
for x,y,t in [(48,15.8,'S1'),(48,55,'S2'),(114,16.3,'S3'),(114,64.5,'S4'),(114,42,'S5'),(140,32,'S6'),(61,62.5,'S7')]:
    a.add_patch(Circle((x,y),2,fc='#fff3ce',ec=SAFE,lw=1.4,zorder=5));a.text(x,y,t,color=SAFE,fontsize=8,weight='bold',ha='center',va='center',zorder=6)
label(a,92,73.5,'S1–S7: álló falra szerelt, fedéllel működtetett kapcsolók',SAFE,10,weight='bold')
line(a,[(41,6),(48,6)],POWER,2.3);label(a,50,6,'táp / motor',POWER,9,ha='left')
line(a,[(75,6),(82,6)],SIG,2.3);label(a,84,6,'elkülönített jelvezeték',SIG,9,ha='left')
save(fig,'electronics-assembly.png')
