"""Generate dimensioned layout schematic (not a CAD render)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle, Polygon
import pathlib
root=pathlib.Path(__file__).resolve().parents[1]
fig,axes=plt.subplots(2,1,figsize=(11,9.3),gridspec_kw={'height_ratios':[1.26,1]})
fig.patch.set_facecolor('#f9fafb')
for ax in axes:
    ax.set_facecolor('#f9fafb'); ax.set_aspect('equal'); ax.axis('off')
steel='#455a6b'; belt='#479c96'; dark='#20303d'; accent='#d87931'
ax=axes[0]
ax.set_xlim(-45,465);ax.set_ylim(-57,260)
ax.set_title('Felülnézet – P0.3 • 120 mm méretezési vázlat',loc='left',fontweight='bold',fontsize=15,pad=12)
ax.add_patch(Rectangle((0,0),358,220,fc='#e3e9ee',ec=steel,lw=2))
ax.add_patch(Rectangle((42,12.75),300,180,fc=belt,ec='#256b66',lw=1.5))
for x in range(52,333,10):ax.plot([x,x],[12.75,192.75],c='#3b8c86',lw=.55)
ax.add_patch(Rectangle((0,3),40,210,fc='#c7d0d6',ec=steel,lw=1))
ax.add_patch(Rectangle((39,3),9,211,fc=accent,ec='#a44b12'))
ax.add_patch(Polygon([(332,12),(350,8),(359,1.4),(416.5,1.4),(427,14.6),(427,50.4),(416.5,63.6),(359,63.6),(350,70.4),(332,72.4)],fc='#ffdfa8',ec=accent,lw=1.5))
# Simplified measured placement of existing sidewall; no copied mesh.
ax.plot([360,416.5,431,431,416.5,360],[-2.5,-2.5,12,53,67.5,67.5],color='#677788',lw=2,ls='--')
ax.plot([358,358],[0,230],color=accent,lw=1,ls=':');ax.annotate('358 mm héj, 2 mm rés',xy=(359,210),xytext=(410,190),ha='center',fontsize=8,color=accent,arrowprops=dict(arrowstyle='->',color=accent))
ax.text(394,86,'Meglévő csúszda\noldalfalai',color=steel,fontsize=8,ha='center')
ax.add_patch(Rectangle((5,198),78,17,fc='#d8a36e',ec=accent,lw=1))
ax.add_patch(Rectangle((95,198),110,17,fc='#b5c5d3',ec=steel,lw=1))
ax.plot([205,205],[0,220],ls='--',c=steel,lw=1.3)

ax.annotate('Fogadó rámpa',xy=(397,32),xytext=(377,-34),ha='center',arrowprops=dict(arrowstyle='->',color=dark),fontsize=10)
ax.annotate('Elülső gát',xy=(43,109),xytext=(-32,179),ha='center',arrowprops=dict(arrowstyle='->',color=dark),fontsize=10)
ax.text(125,206.5,'Elektronika',ha='center',va='center',fontsize=9)
ax.text(43,206.5,'Hajtás',ha='center',va='center',fontsize=9)
ax.annotate('Szállítás előre',xy=(82,103),xytext=(282,103),ha='center',va='center',color='white',fontweight='bold',fontsize=12,arrowprops=dict(arrowstyle='-|>',lw=3,color='white'))
ax.text(185,168,'180 mm széles láncszalag',ha='center',color='white',fontweight='bold',fontsize=10)
ax.text(205,-9,'Nyomtató felőli oldal (y=0)',ha='center',va='top',fontsize=10,color=dark)
ax.annotate('',xy=(0,243),xytext=(360,243),arrowprops=dict(arrowstyle='<->',color=dark,lw=1.5));ax.text(180,247,'360 mm – mért oldalfalpozíció',ha='center',va='bottom',fontsize=10)
ax.annotate('',xy=(-15,0),xytext=(-15,220),arrowprops=dict(arrowstyle='<->',color=dark,lw=1.5));ax.text(-19,110,'220 mm',ha='center',rotation=90,fontsize=10)
ax.text(0,-46,'ELÖL (nyomtató eleje)',ha='left',fontweight='bold',color=dark,fontsize=9);ax.text(429,-46,'HÁTUL',ha='right',fontweight='bold',color=dark,fontsize=9)
ax=axes[1]
ax.set_xlim(-45,465);ax.set_ylim(-24,155)
ax.set_title('Hosszmetszet a csúszda sávjában',loc='left',fontweight='bold',fontsize=15,pad=12)
ax.add_patch(Rectangle((0,0),358,120,fc='#e3e9ee',ec=steel,lw=2,alpha=.8))
ax.add_patch(Rectangle((3,33),352,84,fc='#f9fafb',ec='none'))
ax.add_patch(Rectangle((52,23.7),280,7.6,fc=belt,ec='#256b66'))
ax.add_patch(Rectangle((52,3.7),280,7.6,fc=belt,ec='#256b66'))
for x in (52,332):
    ax.add_patch(Circle((x,17.5),14,fc=belt,ec='#256b66'))
    ax.add_patch(Circle((x,17.5),10,fc='#e3e9ee',ec='#256b66'))
    ax.add_patch(Circle((x,17.5),4,fc=steel))
ax.add_patch(Polygon([(3,32),(54.8,32),(54.8,34),(43,36.6),(3,36.6)],fc=steel))
ax.add_patch(Polygon([(43,36.6),(67.07,31.3),(67.07,32.84),(43,38.14)],fc=accent))
ax.add_patch(Polygon([(43.5,38.03),(52.5,36.05),(52.5,41),(43.5,41)],fc=steel))
ax.add_patch(Polygon([(332,32.4),(427,60),(427,57.6),(332,31.75)],fc='#ffdfa8',ec=accent,lw=1.3))
ax.add_patch(Rectangle((70,22),247,2,fc=steel))
ax.plot([-10,440],[0,0],lw=3,c=dark)
ax.plot([3,205],[118,118],lw=4,c=steel);ax.plot([205,355],[118,118],lw=4,c=steel)
ax.annotate('Felső ág',xy=(130,28),xytext=(240,70),arrowprops=dict(arrowstyle='->',color=dark),ha='left',fontsize=10)
ax.annotate('Visszatérő ág',xy=(265,7),xytext=(270,-15),arrowprops=dict(arrowstyle='->',color=dark),ha='center',fontsize=10)
ax.annotate('1,5 mm szilikonél',xy=(62,32),xytext=(80,82),arrowprops=dict(arrowstyle='->',color=accent),ha='center',fontsize=10,color=accent)
ax.annotate('Cserélhető rámpa',xy=(407,55),xytext=(449,78),arrowprops=dict(arrowstyle='->',color=accent),ha='right',fontsize=10,color=accent)
ax.annotate('',xy=(-13,0),xytext=(-13,120),arrowprops=dict(arrowstyle='<->',color=dark,lw=1.5));ax.text(-17,60,'120 mm',ha='center',rotation=90,fontsize=10)
ax.annotate('',xy=(52,135),xytext=(332,135),arrowprops=dict(arrowstyle='<->',color=dark,lw=1.5));ax.text(192,140,'280 mm tengelytáv',ha='center',fontsize=10)
ax.text(180,102,'Hulladékgyűjtő tér',ha='center',fontsize=12,color=dark,fontweight='bold')
fig.text(.1,.022,'Sematikus ábra, az alkatrészrészleteket és pontos illesztéseket a parametrikus CAD tartalmazza.',fontsize=9,color=steel)
fig.tight_layout(rect=(0.03,.04,.97,.98))
fig.savefig(root/'docs'/'assembly-overview.png',dpi=150,bbox_inches='tight',facecolor=fig.get_facecolor())
