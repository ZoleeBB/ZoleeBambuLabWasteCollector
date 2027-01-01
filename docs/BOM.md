# Alkatrészlista és bevásárlólista – P0.3
2026-12-31. A megadott források magyarországi beszállítók; az ár és készlet változhat. A P0.3 CAD-hez (358 mm-es tartálytest, 62 lánctag) és az egyesített 18 tálcás 3MF-hez készült. A mechanikai lista méretezett; az E0.2 [elektronikai kapcsolási terv](electronics.md) alapján ellenőrzött prototípuslista, fizikai bemérés még nincs. Az alábbi árakat 2026-12-31-én kereskedői listázások alapján ellenőriztük; a HESTORE nettó árakat közöl, a becsült összesítés 27% áfát tartalmaz. Ne rendelj nagy mennyiséget és ne nyomtasd ki a teljes készletet, amíg a próbadarab nem illeszkedik. A két fémrúd-típus méretezése a CAD alapján készült; darabolás előtt ellenőrizd a fizikai mintát.

## 1. Drot Elektro – motor és tengely

| Darab | Alkatrész | Forrás / megjegyzés |
|---:|---|---|
| 1 | GA25-370 12 V 35 rpm fémáttételes DC motor, beépített enkóder, Ø4 D tengely | [Drot Elektro](https://www.drot-elektro.hu/arduino-platform/232470-motor-sebessegvaltoval-es-forgo-enkoder-ga25-370-12v-35rpm.html). A feltüntetett 1,1 Nm nem igazolt tartós terhelési nyomaték. A fizikai tengely/motorfurat, üresjárati és terhelt áram bemérendő. |
| 1 | Ø8 × 500 mm krómozott acél vezetőrúd | [Drot Elektro](https://www.drot-elektro.hu/arduino-platform/148611-acel-vezeto-rud-kromozott-atmero-8-mm-hossza-500-mm.html). Két 211 mm-es tengely vágandó, finoman sorjátlanítva; a hernyócsavarokhoz lapolás. |

A motor és rúd egy rendelésben beszerezhető, mindkettő raktáron volt az ellenőrzéskor. A CAD ehhez a GA25-370-hez készült, nem az N20-hoz. A motorhoz mellékelt 6 pólusú kábel miatt külön enkóder vagy mágnes nem kell. A kutatáskor feltüntetett bruttó ár kb. 5 273 + 2 201 Ft volt, szállítás nélkül; rendeléskor ellenőrizd.

## 2. KLS Design – lánctag csapja

| Darab | Alkatrész | Forrás / megjegyzés |
|---:|---|---|
| 62 + 8 tartalék | Ø3 × 177,5 mm rozsdamentes, egyenes húzott köracél csap, 1.4301 | [KLS Design, Ø3 mm × 3 folyóméter](https://www.klsdesign.hu/termek/rozsdamentes-koracel-3-mm-1-4301-huzott-3-fm/). 62 csap nettó hossza 11,005 m, 70 csap 12,425 m. Négy 3 m-es rúd kb. 64 csapra elég (2 tartalék); 5 × 3 m rúd szükséges, ha 8 tartalék csapot is szeretnél. Ajánlott pontos egyenesre darabolva árajánlatot kérni, szállítás/átvétel miatt. Próba céljára először két-három darab elég. Az oldalon 272 Ft/m tájékoztató jellegű bruttó anyagár szerepelt, így 15 m kb. 4 080 Ft vágás és szállítás nélkül. Kérj ajánlatot 70 db Ø3 × 177,5 mm kész, egyenes, sorjamentes darabra; a teljes mennyiség méretre vágását csak a 3 lánctagos fizikai próba után rendeld meg. |

## 3. Csapágy és rugalmas lehúzó

| Darab | Alkatrész | Forrás |
|---:|---|---|
| 4 (5 ajánlott) | 608-2RS csapágy, 8 × 22 × 7 mm, mindkét oldalon gumitömítés | [Ékszíj.hu CRAFT](https://ekszij.hu/meret/60xx-egysoros-melyhornyu-golyoscsapagy-8x22-craft-csapagy-608-2rs-r-8x22x7-craft) (317,50 Ft/db listázott ár, 5 db = kb. 1 588 Ft) vagy [AXIÁL 608-2RS](https://webshop.axial.hu/axial-shop/sajat-markas-termekek/ister-csapagyak/csapagy-608-2rs.html). |
| 1 | Meglévő 1,5 mm vastag szilikonlemezből kb. 180 × 25 mm-es csík | Saját készlet, nem kell rendelni. [Szabási és beépítési vázlat](wiper-detail.png). Az öt M3×8 süllyesztett fejű rögzítőcsavar a csavarlistában szerepel. |

## 4. HESTORE – elektronika (E0.2, kapcsolási tervhez ellenőrizve)

A pontos alkatrészjelöléseket és az összes vezetéket az [egyszerűsített, lépésenként követhető bekötési útmutató](bekotes-kezdoknek.md) sorolja fel.

| Darab | Alkatrész | Közvetlen link / megjegyzés |
|---:|---|---|
| 1 | Seeed XIAO ESP32-S3 | [10051042](https://www.hestore.hu/prod_10051042.html), már van otthon. |
| 1 | 12 V DC 3 A adapter | Már van otthon. Ellenőrizd a dugó méretét és polaritását. |
| 1 | DRV8871-MK motorvezérlő | [10048030](https://www.hestore.hu/prod_10048030.html), 3,6 A csúcs, nem tartós névleges. A korlátozó ellenállás, hűtés és áramterhelhetőség ellenőrzendő. |
| 1 | MINI560-PRO-5V (U1), 7–32 V → 5 V DC/DC buck | [10049277](https://www.hestore.hu/prod_10049277.html), a korábbi 20 V bemeneti határú modult helyettesíti. 33 × 18 × 5,4 mm. Kimenetet mérni; a listázás beérkezés alatti készletet jelzett, rendelés előtt ellenőrizd. |
| 1 | 5,5 × 2,1 mm panel DC aljzat (Tensility) | [10052768](https://www.hestore.hu/prod_10052768.html). A CAD Ø11 mm kivágása illeszkedik a 10,9 mm-es szerelőfurat-igényhez. A [gyártói adatlap](https://www.tensility.com/products/54-00401) szerinti névleges áram jóval 3 A feletti; a listázott bruttó ár kb. 3 261 Ft. Olcsó, igazolatlan áramterhelhetőségű aljzatot ne használjunk végleges felügyelet nélküli üzemhez. A polaritás és a tényleges illeszkedés ellenőrzendő. |
| 1 | 5,5 × 2,1 mm forrasztható DC dugó (SN10-9) | [10034444](https://www.hestore.hu/prod_10034444.html). A 3 A tartós terhelhetőség nincs igazolva; ha nem megfelelő, az alábbi kész kábel ajánlott a végleges készülékhez. |
| 1 | 5,5 × 2,1 mm DC tápkábel, 3 A | [10046911](https://www.hestore.hu/prod_10046911.html) – a forrasztható dugó helyett/mellé, csak ha méret/polaritás megfelelő. |
| 2 | TSAL-6100 940 nm IR LED | [10036187](https://www.hestore.hu/prod_10036187.html), egy működő + egy tartalék. Alacsony teljesítménnyel, zárt optikai járatban. |
| 2 | IRR940-5F szűrős 940 nm fototranzisztor | [10041890](https://www.hestore.hu/prod_10041890.html), egy működő + egy tartalék. Egyenes optikai sugár, 1,6 mm apertúra, pulzusos differenciamérés. LED-panel zavarás és filament-szőnyeg bemérendő. |
| 10 | 220 Ω ellenállás (4 használatban: R4, R16–R18) | [10020500](https://www.hestore.hu/prod_10020500.html), LED áramkorlátozás kiindulásként. |
| 10 | 10 kΩ ellenállás (5 használatban: R3, R10–R13) | [10020541](https://www.hestore.hu/prod_10020541.html), optikai jel és állapotlogika próba. |
| 10 | 47 kΩ ellenállás (R5) | [10020556](https://www.hestore.hu/prod_10020556.html), RX fototranzisztor felhúzó, 10 kΩ alternatíva a beméréshez. |
| 1 | 5 mm RGB LED, közös katód | [10020307](https://www.hestore.hu/prod_10020307.html), soros ellenállás színenként. |
| 1 | ONPOW OP12V-12M, 12 mm NO gomb (S1 kézi vezérlés) | [10037302](https://www.hestore.hu/prod_10037302.html), DC-re is listázott, kisáramú GPIO-jelként; kontaktus bemérendő. A beépítés mélysége bemérendő. |
| 1 + 1 tartalék | 1N5819 Schottky dióda (D3, 1 A / 40 V) | [10022245](https://www.hestore.hu/prod_10022245.html), külső 5 V út. |
| 1 + 1 tartalék | SB560 5 A / 60 V Schottky (D1) | [10022232](https://www.hestore.hu/prod_10022232.html), fordított polaritás ellen, THT; hűtés bemérendő. |
| 1 + 1 tartalék | P6SMBJ15A egyirányú TVS (TVS1), 15 V stand-off | [10046889](https://www.hestore.hu/prod_10046889.html), SMB SMD; rövid, erős rézpadra forrasztva, szükség esetén SMB hordozó. Nem folyamatos túlfeszültségvédelem. |
| 10 | 1 kΩ / 0,6 W ellenállás (R1, R6–R9, R15) | [10020517](https://www.hestore.hu/prod_10020517.html), motorág kisütő és jelsoros; 6 felhasznált. |
| 3 | 100 kΩ / 0,6 W ellenállás (R14) | [10020564](https://www.hestore.hu/prod_10020564.html), ADC osztó. |
| 1 | 5 × 20 mm zárt lengő biztosítéktartó | Saját készlet. 12 V DC-re alkalmas, legalább 3 A terhelhetőségű, szigetelt tartó; a vezetékbe iktatva, a DC aljzathoz közel, mechanikailag rögzítve. A külső méret és huzalkivezetés bemérendő. |
| 2 | 5 × 20 mm 2 A biztosíték (F1, első jelölt) | Saját készlet, ha a típus igazoltan DC-re alkalmas, megfelelő megszakítóképességgel. Gyors/lomha karakterisztika, végleges áramérték (legfeljebb 3 A) a terhelt motoráram, vezeték, tápegység és indítóáram alapján. |
| 2 + 1 tartalék | 470 µF / 35 V low-ESR elektrolit (C1/2) | [10028485](https://www.hestore.hu/prod_10028485.html), Ø10×16 mm, 105 °C; a korábbi 25 V helyett. |
| 10 | 100 nF / 50 V X7R kerámia, THT | [10023472](https://www.hestore.hu/prod_10023472.html) – zavarszűrés: C3–C8 (6 használatban, 4 tartalék). |
| 2 m (ha nincs) | 2 × 0,5 mm² tiszta réz sodrott vezeték | [10024849](https://www.hestore.hu/prod_10024849.html), 12 V és motor. |
| 2 (ha nincs) | 70 × 50 mm FR4 univerzális próbapanel | [10036769](https://www.hestore.hu/prod_10036769.html), jel- és táprész külön; egyik a 94 × 67 mm tartóra, további elhelyezés bemérendő. |
| szükség szerint | 0,14–0,25 mm² jelvezeték, zsugorcső, megfelelő csatlakozók, távtartók és kábelrögzítők | [HESTORE](https://www.hestore.hu/) – meglévő készlet használható, pontos darabszám a huzalozási terv szerint. |

Az első, mechanikától elválasztott asztali beméréshez motor, driver, áramkorlátozott táp és optikai kapu szükséges. A felhasználó kérésére nincs relé, mikrokapcsoló vagy külön VM-visszajelző optocsatoló. Az áramkorlát, biztosíték, csatlakozók, burkolat, hőmérséklet és leállási idő fizikai ellenőrzése szükséges. Nincs automatikus fedéllekapcsolás; nyitás és ürítés előtt a DC és USB csatlakozót ki kell húzni.

## 5. HESTORE / saját készlet – kötőelemek

A mennyiségek a CAD rögzítési pontjaihoz tartalékot tartalmazó javaslatok. A csavarfejek tényleges magasságát és a menetmélységet a nyomtatott mintán ellenőrizd, ne használj túl hosszú motorcsavart; a motor gyártója által megengedett benyúlás a döntő.

| Mennyiség | Alkatrész | Forrás |
|---:|---|---|
| **15** | M3 × 5 hernyócsavar (6 lánckerék, 1 gallér, 2 fogaskerék, 6 tartalék) | [10032540](https://www.hestore.hu/prod_10032540.html). Fogaskerék acélanyájában a CAD alapján várhatóan elég; a Ø4/Ø8 tengelylapoláson fizikai menetfogás és rögzítés próbája szükséges. M3×8 csak tartalék alternatíva, ha az 5 mm tényleg nem elég. |
| 20 | M3 acél hatlapú anya (hordozók, fogaskerék, motortartó, PCB) | [10023119](https://www.hestore.hu/prod_10023119.html) – DIN934, acél, nem műanyag |
| 25 | M3 × 6 süllyesztett fejű csavar | [10022754](https://www.hestore.hu/prod_10022754.html), motor, hidak, vezetők, fedél. |
| 20 | M3 × 8 süllyesztett fejű csavar | [M3×8 DIN965](https://www.hestore.hu/prod_10022755.html), ebből 5 db az 1,5 mm-es szilikon szorítólécéhez. |
| 12 | M3 × 12 süllyesztett fejű csavar | [10022757](https://www.hestore.hu/prod_10022757.html) |
| 15 | M2,5 × 6 csavar (vezetők, szervizfedél, tartó) | [10028164](https://www.hestore.hu/prod_10028164.html) |
| 1 | PETG-kompatibilis kétkomponensű ragasztó | Saját készlet vagy barkácsáruház; anyagpróba a tényleges PETG-vel. |

Nyolc M3 hordozórögzítő, két motorcsavar, két motortartó talpcsavar, nyolc alátámasztó fedél csavar, három hídcsavar, két hátsó gátrögzítő és két rámpacsavar, öt lehúzóbilincs-rögzítő, nyolc oldalperem, a külső fedelek és a két tető rögzítői. A fedél és a kisebb tartók csavarjai nem érhetnek be a mozgó szalagtérbe.

## 6. Becsült anyagköltség és rendelési sorrend

| Beszerzés | Becsült ár, Ft (áfával) |
|---|---:|
| Drot Elektro (motor + Ø8 tengelyanyag) | 7 474 |
| KLS Design (5 × 3 m, 15 m Ø3 köracél) | 4 080, vágás nélkül |
| Ékszíj.hu (5 db csapágy) | 1 588 |
| Szilikonlehúzó | 0 (saját készlet) |
| HESTORE korábbi összeállítás (a fenti módosítások előtt) | kb. 12–13 ezer |
| E0.2 módosítások (tápvédelem, ellenállások, gomb és kondenzátorok) | az aktuális kosárból ellenőrizendő |
| Összesen | a korábbi 26–27 ezer Ft becslés már nem aktuális; E0.2 után újraszámolandó |

A becslés nem rendelési ajánlat; vágási díj, szállítás, egyéb szerelési kellékek, ragasztó, filament és az E0.2 módosítások nincsenek benne. A XIAO és a 12 V / 3 A adapter már rendelkezésre áll. Az optika a jelenlegi CAD-ben 940 nm-es, szűrt, apertúrázott IR fénykapu, nem lézer; a LED világítás és a vékony filamentréteg melletti működését próba igazolja. Ha nem megfelelő, a moduláris rámpát kell módosítani.

A mechanikai próba után a fémcsapok végleges vágása. Az E0.2 bekötési terv kész; a hardver, burkolat, áramkorlát, hőviszonyok és optika még fizikai próbát igényelnek. A P0.3 prototípust kizárólag felügyelet mellett teszteljük.

PETG: ha nincs elegendő készleten, [eSUN PETG-Basic 1 kg, Blacktip](https://www.blacktip.hu/eSun-PETG-Basic-filament-175-mm-1-kg-fekete-in63281) (4 190 Ft/kg listázott ár) vagy [3DJake](https://www.3djake.hu/esun/petg-basic-black-1). A rendelkezésre álló 3 kg tartalékot is magában foglaló javaslat, nem tényleges anyagfogyasztás. A konkrét filamentprofil a gyártói adatlap és a nyomtatási próba szerint állítandó.

## 7. Nyomtatható alkatrészek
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
