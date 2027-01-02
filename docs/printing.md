# Bambu Studio projektek – P0.3

P1S, 0,4 mm fúvóka, Textured PEI Plate, egyetlen Generic PETG filament. A fájlok natív Bambu 3MF-projektstruktúrával, tálcákkal és szerkeszthető folyamat-/tárgyszintű paraméterekkel készültek. Nincs bennük kész g-code, nem indítanak nyomtatást. A korábbi P0–P0.2 változatok helyett a P0.3 geometriát tartalmazzák.

**Ajánlott teljes projekt: [P0_3_Teljes_gyujto_P1S_PETG.3mf](../models/bambu/P0_3_Teljes_gyujto_P1S_PETG.3mf).** Egyetlen 3MF-ben 18 tálca, 30 különböző alkatrésztípus, összesen 163 nyomtatandó példány (162 szükséges + 1 opcionális terelő). A próbaprojekt többletdarabjait nem duplikálja.

**Alternatív, három filamentes változat:** [P0_3_Teljes_gyujto_P1S_PETG_atlatszo_fedok.3mf](../models/bambu/variants/P0_3_Teljes_gyujto_P1S_PETG_atlatszo_fedok.3mf). A felhasználó színkiosztását megőrző teljes, 18 tálcás projekt (163 példány); az áttetsző 3-as PETG-hez lassabb, csökkentett hűtésű profil, 35% egyirányú kitöltés, 6-6 tömör réteg és az első tető illesztőfüleihez támasz. A 3-as filament a két tetőn és 4 illesztőkulcson szerepel. A geometria és a tálcaelhelyezés változatlan. Az eredeti egyszínű projektet nem váltja fel, és nem része a generált öt projekt alap-auditjának; a ZIP/3MF szerkezetet és példányszámot ellenőriztük, a tényleges szeletelést és áttetszőséget a P1S-en kell próbálni. A 3-as PETG anyagprofilját és AMS-hozzárendelését ellenőrizd, nyomtatás előtt szárítsd az anyagot.

| Tálca az egyesített projektben | Tartalom | Réteg |
|---|---|---:|
| 1 | Csúszdafogadó és motortartó (először ezt próbáld) | 0,16 mm |
| 2–8 | 62 lánctag és 62 csapzáró dugó, hét tálcán | 0,16 mm |
| 9 | 6 lánckerék, 4 csapágyhordozó, 2 fogaskerék, 1 tengelygallér | 0,16 mm |
| 10–17 | Két héj, két tető, belső vezetők, gát, szervizfedelek, tartók, 4 illesztőkulcs | 0,20 mm |
| 18 | Opcionális terelő – csak a hulladékteszt után | 0,20 mm |

A rétegmagasság, falak, felső/alsó héjak, kitöltés, támasz, perem és kitöltési irány tárgyanként vannak beállítva. Minden tálcán egységes az effektív rétegmagasság. Az egyesített projekt globálisan a finomabb, konzervatív 0,16 mm-es profilból indul (35 mm/s külső fal, 55 mm/s belső fal); a nagyobb szerkezeti darabok 0,20 mm-es tárgyszintű felülbírálást kapnak, de az óvatos sebesség közös. Ez lassabb lehet, mint a korábbi külön testprojekt. A Bambu Studio Tárgyak (Objects) beállításainál láthatók az egyéni értékek; szeleteléskor ellenőrizd azokat. Az egyesített, 18 tálcás projektet **nem kell a részprojektekkel együtt kinyomtatni**. A meglévő csúszda, fémcsapok, tengelyek, csapágyak, szilikon és elektronika nem nyomtatandó alkatrészek.

A korábbi részprojektek továbbra is rendelkezésre állnak (pl. rövid próba céljára):

| Projekt | Tálca | Tartalom |
|---|---:|---|
| [P0_00_Proba_P1S_PETG.3mf](../models/bambu/P0_00_Proba_P1S_PETG.3mf) | 2 | 20 próbadarab; 1. szalag/hajtás, 2. javított csúszdafogadó és motortartó. A csúszda miatt ebben a külön próbaprojektben a **2. tálcával** kezdj. |
| [P0_01_Tartaly_P1S_PETG.3mf](../models/bambu/P0_01_Tartaly_P1S_PETG.3mf) | 8 | Két héj, két tető, két támasz, gát/peremek, fedelek és tartók. |
| [P0_02_Futoszalag_P1S_PETG.3mf](../models/bambu/P0_02_Futoszalag_P1S_PETG.3mf) | 9 | 6×9 + 1×8 = 62 lánctag és 62 csapdugó, hajtás és csatlakozó. |
| [P0_03_Opcionalis_terelo_P1S_PETG.3mf](../models/bambu/P0_03_Opcionalis_terelo_P1S_PETG.3mf) | 1 | Kísérleti terelő; csak akkor nyomtasd, ha a hulladékáramlás próba indokolja. |

A próbaalkatrészek később felhasználhatók, ha megfelelően sikerültek; a teljes készletből kézzel törölheted a már kész megfelelő darabokat, vagy tartaléknak nyomtathatod a mintákat. Nyomtatás előtt ellenőrizd a kiválasztott tálcát és AMS/PETG-hozzárendelést.

## Paraméterek és indoklás

| Alkatrész | Réteg | Fal | Kitöltés | Tálcaorientáció, támasz |
|---|---:|---:|---:|---|
| Tartályhéj | 0,20 mm | 4 | 25% gyroid | alj a tálcán, 5 mm külső perem, fás automatikus támasz a tálcáról; zárt elektronikai rekesz teteje híd, ellenőrizd a szeletelő előnézetben |
| Tető | 0,20 mm | 4 | 25% gyroid | széles külső oldal lefelé, 4 mm perem, nincs támasz |
| Lánctag | 0,16 mm | 5 | 100% | teljes kopófelület lefelé; hosszanti Y tengely, 90° fő kitöltési irány, 3 mm perem; teardrop csapfurat támasz nélkül |
| Fogaskerekek, lánckerekek, gallér | 0,16 mm | 5 | 100% | laposan, furatok függőlegesen, 2 mm perem, támasz nélkül |
| Csapágyhordozók | 0,16 mm | 5 | 65% | lapos alap, csapágyfészek felül, támasz nélkül |
| Motortartó | 0,16 mm | 5 | 65% | motorfelfekvő felület lefelé, fő furat függőleges, 3 mm perem, normál automatikus támasz |
| Csúszdafogadó | 0,16 mm | 4 | 40% | az illesztőnyelv alja lefelé; 5 mm perem, normál támasz a rámpa alá |
| Belső szalagtámaszok | 0,20 mm | 4 | 35% | bordák lefelé, 4 mm perem, normál támasz, eltávolítás után simítsd le az alsó ág felőli esetleges sorjákat |
| Oldalperemek | 0,20 mm | 4 | 100% | széles rögzítő oldalfelület lefelé, hosszanti síkbeli szálirány, 2 mm perem |
| Elülső gát, szorítóléc, hátsó gát | 0,20 mm | 4 | 60% | elülső híd sík alsó felülettel lefelé, szorítóléc sík külső felülettel lefelé, támasz nélkül; hátsó gát dőlésszöge korrigálva, hogy teljes hátoldala feküdjön a tálcán |
| Dugó | 0,16 mm | 4 | 100% | peremes vége lefelé, 1,2 mm külső perem |

PETG-beállítás: 255 °C fúvóka, 70 °C Textured PEI, első réteg 0,20 mm, legfeljebb 9 mm³/s térfogatáram; lassított külső fal (35/45 mm/s), első réteg 22 mm/s, híd 25 mm/s. Ezek Generic PETG kiindulási beállítások, **a saját filament adatlapja és a P1S-en bevált profil az elsődleges**. A tényleges filament más, akkor a filamentprofilt módosítsd, ne a tárgyankénti erősségi beállítást. A perem eltávolításakor ne sérüljön a csapfurat vagy a fog.
A lánctag rugalmas összekötését a fémcsap adja, ezért TPU nem kell. A lehúzóél a felhasználó meglévő 1,5 mm-es szilikonlemezéből szabható, nem nyomtatandó. A csík és rögzítőrések méreteit a [szabási vázlat](wiper-detail.png) adja. A 16. tálcán lévő elülső hidat és szorítólécet előzetesen próbáld össze a saját szilikonnal.

## Ellenőrzések és korlátok

A [bambu-project-audit.json](bambu-project-audit.json) a tényleges 3MF ZIP/XML szerkezetet, mesh-eket, összes példányt, réteg/anyag/profil attribútumokat, a P1S 256 × 256 mm tálca határait és a tiltott sarkot, valamint a peremekkel bővített befoglaló téglalapok metszetmentességét ellenőrzi. Az orientáció után minden alkatrész stabil érintkező felülettel fekszik a tálcán (a rámpa támaszra szorul). A támaszok tényleges alakja és anyagigénye csak Bambu Studio szeleteléskor látszik; az ellenőrzés nem helyettesíti a programban való megnyitást vagy a szeletelést. A munkakörnyezetben Bambu Studio futtatható program nem áll rendelkezésre; a projektfájlok a felhasználó korábban csatolt P1S projekt technikai konfigurációjára és a Bambu Studio megnyitási formátumára épülnek.

A nyomtatás indítása előtt a Bambu Studio szeletelő előnézetében ellenőrizd a támaszokat, az első réteget, a fogaskerekek/nyelv méreteit, a tálca típusát, és az AMS-ben a tényleges PETG-t. Különösen a hosszú héjak belső vezetőléceit, vak fogózsebeinek tetejét és a 19,5 mm-es elektronikai rekesz áthidalását: ott ne maradjon eltávolíthatatlan támasz. A 3MF-ek nem hardveres teszt eredményei.

Újragenerálás: `python3 tools/make_bambu_projects.py` (csak az egyesített projekt: `python3 tools/make_bambu_projects.py --combined-only`), majd `python3 tests/check_bambu_projects.py`. A `tools/p1s_petg_base.json` a korábban csatolt P1S projekt technikai nyomtató-/PETG-konfigurációjából származó, egyetlen filamentre leegyszerűsített beállítás; a csúszda geometriája, képei, licencadatai, felhasználónév és hálózati hozzáférési adatok nem részei a projektnek.
