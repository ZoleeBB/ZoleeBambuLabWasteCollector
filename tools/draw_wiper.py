"""Dimensional cutting and setting sketch for the user's 1.5 mm silicone sheet."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, FancyBboxPatch
root=Path(__file__).resolve().parents[1]
fig,axes=plt.subplots(2,1,figsize=(11,8),gridspec_kw={'height_ratios':[1,1.3]})
fig.patch.set_facecolor('white')
INK='#243b50'; SIL='#e9a14a'; HARD='#657e91'; B='#78b9ad'; MUTED='#576b7a'
def arrow(ax,a,b,label,off=(0,0),fs=10):
    ax.annotate('',a,b,arrowprops=dict(arrowstyle='<->',color=INK,lw=1.2))
    ax.text((a[0]+b[0])/2+off[0],(a[1]+b[1])/2+off[1],label,ha='center',va='center',color=INK,fontsize=fs)
def note(ax,xy,xytext,label,ha='center'):
    ax.annotate(label,xy,xytext,ha=ha,color=INK,fontsize=10,arrowprops=dict(arrowstyle='->',color=INK,lw=1.2))
ax=axes[0];ax.set_title('1. Vágási minta – 1,5 mm vastag szilikon (nem nyomtatandó)',loc='left',fontweight='bold',color=INK,fontsize=14)
ax.set_xlim(-19,199);ax.set_ylim(-15,40);ax.set_aspect('equal');ax.axis('off')
# Y direction of assembly drawn horizontally. Mounted edge at v=0, free edge v=25.
pts=[(0,0),(180,0),(180,12),(178.25,12),(178.25,25),(2.75,25),(2.75,12),(0,12)]
ax.add_patch(Polygon(pts,fc='#f9d59f',ec=INK,lw=1.3))
for u in (6,46,86,126,166):
    ax.add_patch(FancyBboxPatch((u-1.75,5.2-3.25),3.5,6.5,boxstyle='round,pad=0,rounding_size=1.75',fc='white',ec=INK,lw=1))
ax.plot([0,180],[12,12],ls='--',color=MUTED,lw=.9)
arrow(ax,(0,34),(180,34),'180 mm',(0,2.1));arrow(ax,(-11,0),(-11,25),'25 mm',(-5,0))
for u in (6,46,86,126,166): ax.text(u,-3,str(u),ha='center',va='top',fontsize=8,color=MUTED)
ax.text(90,-9,'Furatközéppontok a bal éltől (mm); 5,2 mm a befogási éltől',ha='center',fontsize=9,color=INK)
ax.text(90,19,'Szabad él – a szalag felé',ha='center',fontsize=11,fontweight='bold',color=INK)
ax.annotate('6,5 × 3,5 mm hosszfurat',xy=(126,5.2),xytext=(150,-7),ha='left',fontsize=8,color=INK,arrowprops=dict(arrowstyle='->',color=INK))
ax.text(180,28,'Sarokkivágások: kb. 2,75 / 1,75 mm,\na peremekhez igazítva (próba után).',ha='right',va='bottom',fontsize=8,color=MUTED)
ax=axes[1];ax.set_title('2. Beépítési metszet – névleges geometria',loc='left',fontweight='bold',color=INK,fontsize=14)
ax.set_xlim(23,83);ax.set_ylim(25,49);ax.set_aspect('equal');ax.axis('off')
plane=lambda x:34+.22*(54.8-x)
tip=54.8+(34-31.3)/.22
t=1.5*(1+.22**2)**.5
ax.add_patch(Polygon([(27,32),(54.8,32),(54.8,34),(43,plane(43)),(27,plane(43))],fc=HARD,ec=INK))
ax.add_patch(Rectangle((52,27.5),28,3.8,fc=B,ec=INK))
ax.add_patch(Polygon([(43,plane(43)),(tip,31.3),(tip,31.3+t),(43,plane(43)+t)],fc=SIL,ec=INK))
ax.add_patch(Polygon([(43.5,plane(43.5)+t),(52.5,plane(52.5)+t),(52.5,41),(43.5,41)],fc='#bcc9d0',ec=INK))
# flush screw profile; bottom at z=33
ax.add_patch(Polygon([(45,41),(51,41),(49.5,39.4),(49.5,33),(46.5,33),(46.5,39.4)],fc='#425666',ec=INK,lw=.8))
note(ax,(48,40.5),(35,46.6),'M3 × 8\n5 csavar')
note(ax,(52,39.7),(61,46.6),'Illeszkedő szorítóléc')
note(ax,(60,33),(74,41.5),'1,5 mm szilikon')
arrow(ax,(54.8,29),(tip,29),'≈12,3 mm',(0,0.6),9)
note(ax,(54.8,31.95),(35,27),'Merev él: 0,7 mm rés')
note(ax,(tip,31.3),(74,36.5),'Csak éppen érjen hozzá')
ax.annotate('Szalag előre',xy=(55,25.8),xytext=(79,25.8),ha='right',va='center',color=INK,fontsize=9,arrowprops=dict(arrowstyle='-|>',lw=1.3,color=INK))
fig.text(.06,.018,'Nem méretarányos nyomtatási sablon. A vágást a fenti mm-méretek alapján végezd; a szilikon keménysége és az áramterhelés fizikai próba kérdése.',fontsize=9,color=MUTED)
fig.tight_layout(rect=(.03,.04,.97,.98))
fig.savefig(root/'docs'/'wiper-detail.png',dpi=180,bbox_inches='tight')
