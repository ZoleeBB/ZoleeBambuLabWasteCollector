# Alkatrészlista és rendelési javaslat – P0
2026-12-31. A megadott források magyarországi beszállítók; az ár és készlet változhat. Ez a prototípus mechanikához tartozó lista, az elektromos rész még előzetes. Ne rendelj nagy mennyiséget és ne nyomtasd ki a teljes készletet, amíg a próbadarab nem illeszkedik. A két fémrúd-típus méretezése a CAD alapján készült; darabolás előtt ellenőrizd a fizikai mintát.

## 1. Drot Elektro – motor és tengely

| Darab | Alkatrész | Forrás / megjegyzés |
|---:|---|---|
| 1 | GA25-370 12 V 35 rpm fémáttételes DC motor, beépített enkóder, Ø4 D tengely | [Drot Elektro](https://www.drot-elektro.hu/arduino-platform/232470-motor-sebessegvaltoval-es-forgo-enkoder-ga25-370-12v-35rpm.html). A feltüntetett 1,1 Nm nem igazolt tartós terhelési nyomaték. A fizikai tengely/motorfurat, üresjárati és terhelt áram bemérendő. |
| 1 | Ø8 × 500 mm krómozott acél vezetőrúd | [Drot Elektro](https://www.drot-elektro.hu/arduino-platform/148611-acel-vezeto-rud-kromozott-atmero-8-mm-hossza-500-mm.html). Két 211 mm-es tengely vágandó, finoman sorjátlanítva; a hernyócsavarokhoz lapolás. |

A motor és rúd egy rendelésben beszerezhető. A kutatáskor feltüntetett bruttó ár kb. 5 239 + 2 201 Ft volt, szállítás nélkül; rendeléskor ellenőrizd.

## 2. KLS Design – lánctag csapja

| Darab | Alkatrész | Forrás / megjegyzés |
|---:|---|---|
| 62 + 8 tartalék | Ø3 × 177,5 mm rozsdamentes, egyenes húzott köracél csap, 1.4301 | [KLS Design, Ø3 mm × 3 folyóméter](https://www.klsdesign.hu/termek/rozsdamentes-koracel-3-mm-1-4301-huzott-3-fm/). 62 csap nettó hossza 11,005 m, 70 csap 12,425 m. Négy 3 m-es rúd kb. 64 csapra elég (2 tartalék); 5 × 3 m rúd szükséges, ha 8 tartalék csapot is szeretnél. Ajánlott pontos egyenesre darabolva árajánlatot kérni, szállítás/átvétel miatt. Próba céljára először két-három darab elég. |

## 3. Csapágy és rugalmas lehúzó

| Darab | Alkatrész | Forrás |
|---:|---|---|
| 4 (5 ajánlott) | 608-2RS csapágy, 8 × 22 × 7 mm, mindkét oldalon gumitömítés | [Ékszíj.hu CRAFT](https://ekszij.hu/meret/60xx-egysoros-melyhornyu-golyoscsapagy-8x22-craft-csapagy-608-2rs-r-8x22x7-craft) vagy [AXIÁL 608-2RS](https://webshop.axial.hu/axial-shop/sajat-markas-termekek/ister-csapagyak/csapagy-608-2rs.html). |
| 1 | 200 × 200 × 0,5 mm szilikonlemez (vágott, kb. 185–190 mm széles csík, tényleges hídhoz szabva) | [Szilikonbolt](https://szilikonbolt.hu/id/02412-Szilikon-lemez-200x200x0-5-mm); [1 mm alternatíva](https://szilikonwebaruhaz.hu/id/00297-Szilikon-lemez-200x200x1-mm). 0,5 mm elsődleges. Vékony, cserélhető, ne préselje a szalagot. |

## 4. HESTORE – elektronika (előzetes lista, P2-ben véglegesítendő)

| Darab | Alkatrész | Közvetlen link / megjegyzés |
|---:|---|---|
| 1 | Seeed XIAO ESP32-S3 | [10051042](https://www.hestore.hu/prod_10051042.html), már van otthon. |
| 1 | 12 V DC 3 A adapter | Már van otthon. Ellenőrizd a dugó méretét és polaritását. |
| 1 | DRV8871-MK motorvezérlő | [10048030](https://www.hestore.hu/prod_10048030.html), 3,6 A csúcs, nem tartós névleges. A korlátozó ellenállás, hűtés és áramterhelhetőség ellenőrzendő. |
| 1 | MINI560-5V-5A DC/DC buck modul | [10042375](https://www.hestore.hu/prod_10042375.html), 12 V → 5 V, tényleges folyamatos terhelést és feszültséget bemérni. |
| 1 | 5,5 × 2,1 mm panel DC aljzat (Tensility) | [10052768](https://www.hestore.hu/prod_10052768.html). A ház Ø10,9 mm kivágással készült; az aljzat külső mérete és polaritás ellenőrzendő. |
| 1 | 5,5 × 2,1 mm forrasztható DC dugó (SN10-9) | [10034444](https://www.hestore.hu/prod_10034444.html). A 3 A tartós terhelhetőség nincs igazolva; ha nem megfelelő, az alábbi kész kábel ajánlott a végleges készülékhez. |
| 1 | 5,5 × 2,1 mm DC tápkábel, 3 A | [10046911](https://www.hestore.hu/prod_10046911.html) – a forrasztható dugó helyett/mellé, csak ha méret/polaritás megfelelő. |
| 2 | TSAL-6100 940 nm IR LED | [10036187](https://www.hestore.hu/prod_10036187.html), egy működő + egy tartalék. Alacsony teljesítménnyel, zárt optikai járatban. |
| 2 | IRR940-5F szűrős 940 nm fototranzisztor | [10041890](https://www.hestore.hu/prod_10041890.html), egy működő + egy tartalék. Egyenes optikai sugár, 1,6 mm apertúra, pulzusos differenciamérés. LED-panel zavarás és filament-szőnyeg bemérendő. |
| 5 | 220 Ω ellenállás | [10020500](https://www.hestore.hu/prod_10020500.html), LED áramkorlátozás kiindulásként. |
| 5 | 10 kΩ ellenállás | [10020541](https://www.hestore.hu/prod_10020541.html), optikai jel és állapotlogika próba. |
| 5 | 47 kΩ ellenállás | [10020556](https://www.hestore.hu/prod_10020556.html), optikai próba alternatív szinthez. |
| 1 | 5 mm RGB LED, közös katód | [10020307](https://www.hestore.hu/prod_10020307.html), soros ellenállás színenként. |
| 1 | 12 mm nyomógomb, pillanatkapcsoló, NO | [10047878](https://www.hestore.hu/prod_10047878.html). |
| 2 | 1N5819 Schottky dióda (1 A / 40 V) | [10022245](https://www.hestore.hu/prod_10022245.html); külső 5 V és USB tápút leválasztása a XIAO gyártói kapcsolása alapján. Végleges tápút és feszültségesés ellenőrzése P2-ben. |
| 1 | 32 V késes autóbiztosíték tartó, NYÁK | [10023840](https://www.hestore.hu/prod_10023840.html), megfelelő próba-/táppanelre mechanikailag rögzítve. |
| 2+2 | 2 A és 3 A 32 V normál késes autó biztosíték | [2 A](https://www.hestore.hu/prod_10040279.html), [3 A](https://www.hestore.hu/prod_10040280.html); végleges érték terhelt motoráram, vezeték, adapter, driver és indítóáram alapján. |
| 1–2 | 470 µF / 25 V alacsony impedanciájú kondenzátor | [10030657](https://www.hestore.hu/prod_10030657.html) (SMD); a motorvezérlő közelébe, valódi áramköri terv szerint. |
| szükség szerint | 100 nF kerámia, 0,5 mm² tápkábel és 0,14–0,25 mm² jelvezeték, zsugorcső, perforált panel, megfelelő csatlakozók | [HESTORE](https://www.hestore.hu/) – meglévő készlet használható; konkrét darabszámokat a huzalozási tervben adjuk meg. |

Az első működő elektromos prototípushoz a motor, driver, táp és optikai kapu elég a beméréshez. A fedélretesz, motor tápáram-korlátozás, biztosíték, vezetékek rögzítése és csatlakozó méretezése a P2-ben kötelezően ellenőrzendő. A mechanikai burkolat önmagában nem biztonsági retesz.

## 5. HESTORE / saját készlet – kötőelemek

A mennyiségek a CAD rögzítési pontjaihoz tartalékot tartalmazó javaslatok. A csavarfejek tényleges magasságát és a menetmélységet a nyomtatott mintán ellenőrizd, ne használj túl hosszú motorcsavart; a motor gyártója által megengedett benyúlás a döntő.

| Mennyiség | Alkatrész | Forrás |
|---:|---|---|
| 10 | M3 × 5 hernyócsavar (6 lánckerék, 1 gallér, tartalék) | [10032540](https://www.hestore.hu/prod_10032540.html) |
| 4 | M3 × 8–10 hernyócsavar (fogaskerekek, acélanyába) | [HESTORE keresés](https://www.hestore.hu/search.php?q=M3%20herny%C3%B3csavar) |
| 20 | M3 acél hatlapú anya (hordozók, fogaskerék, motortartó, PCB) | [Anyák](https://www.hestore.hu/cat_226.html) – acél, nem műanyag |
| 25 | M3 × 6 süllyesztett fejű csavar | [HESTORE keresés](https://www.hestore.hu/search.php?q=M3%20x%206), motor, hidak, vezetők, fedél. |
| 20 | M3 × 8 süllyesztett fejű csavar | [M3×8 DIN965](https://www.hestore.hu/prod_10022755.html) |
| 12 | M3 × 12 süllyesztett fejű csavar | [HESTORE keresés](https://www.hestore.hu/search.php?q=M3%20x%2012) |
| 15 | M2,5 × 6 csavar (vezetők, szervizfedél, tartó) | [HESTORE keresés](https://www.hestore.hu/search.php?q=M2.5%20x%206) |
| 1 | PETG-kompatibilis kétkomponensű ragasztó | Saját készlet vagy barkácsáruház; anyagpróba a tényleges PETG-vel. |

Nyolc M3 hordozórögzítő, két motorcsavar, két motortartó talpcsavar, nyolc alátámasztó fedél csavar, három hídcsavar, két hátsó gátrögzítő és két rámpacsavar, öt lehúzóbilincs-rögzítő, nyolc oldalperem, a külső fedelek és a két tető rögzítői. A fedél és a kisebb tartók csavarjai nem érhetnek be a mozgó szalagtérbe.

## 6. Nyomtatható alkatrészek
`models/` – teljes darabszám. PETG ajánlott kopásállósága és az üzemi környezet miatt; 3 kg rendelkezésre álló filament célszerű az összes alkatrészhez és a próbadarabokhoz (tényleges fogyasztás a szeletelőből).

| STL | db | Funkció |
|---|---:|---|
| link | 62 | 180 mm széles lánctag |
| pin_cap | 62 + tartalék | fémcsap záródugó |
| sprocket | 6 | 3-3 szinkron lánckerék |
| gear_motor / gear_axle | 1+1 | hajtás |
| shaft_collar | 1 | hátsó tengely gallér |
| bearing_carrier | 4 | csapágyhordozók |
| motor_mount | 1 | motortartó |
| shell_front / shell_rear | 1+1 | tartály alja/oldala |
| splice_key | 4 | ragasztási illesztőkulcs |
| deck_front / deck_rear | 1+1 | szalag alátámasztása |
| skirt_left_front / skirt_left_rear | 1+1 | bal oldali perem |
| skirt_right_front / skirt_right_rear | 1+1 | jobb oldali perem |
| inlet | 1 | meglévő csúszda csatlakozó és szenzorhely |
| bridge / wiper_clamp | 1+1 | elülső gát és szilikon rögzítése |
| rear_guard | 1 | hátsó terelő |
| cover_drive / cover_idler / cover_electronics | 1+1+1 | szervizburkolatok |
| pcb_tray / xiao_holder | 1+1 | elektronika tartó |
| lid_front / lid_rear | 1+1 | szerszámmal levehető tető |
| pin_service_cover | 1 | lánc összezáró nyílás fedél |
| front_diverter | 1 (opció) | kísérleti elülső terelő |

A P0 próbatálcában a kritikus alkatrészminták már elhelyezve szerepelnek. A teljes alkatrészkészlet csak a fizikai próbák sikeressége után nyomtatandó.
