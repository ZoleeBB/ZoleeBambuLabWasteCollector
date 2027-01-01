# Elektronika – E0.2 kapcsolási és szerelési terv a P0.3 mechanikához

2026-12-31 · **Prototípus, még nem bemért vagy biztonságminősített készülék.** A felhasználó kérésére a relé, a fedél-/csúszda-mikrokapcsolók és az ezekhez tartozó VM-visszajelző optocsatoló kikerültek. Nincs automatikus hardveres fedéllekapcsolás. A P0.3 mechanika 120 mm magas; az E0.2 kapcsolás változatlan. Csak 12 V SELV adapterrel, felügyelet mellett próbáld; nincs 230 V a készülékben.

## 1. Kapcsolási rajzok

**Próbanyáktervezéshez:** [KiCad/PDF kapcsolási rajz és külön forrpont-/kábelköteg-lista](probanyak-E02.md). Ez csak a nyákra kerülő passzív alkatrészeket rajzolja; a soros ellenállások, diódák és biztosíték a kábelben, C5/C6 a motornál/enkódernél maradnak. Az alábbi rajzok és teljes bekötések változatlanul érvényesek.

![Tápellátás](electronics-power.png)

![Vezérlés, optika és enkóder](electronics-signals.png)

A rajzok az azonos nevű hálózatokat összekötöttnek tekintik. J1 = DC aljzat, U1 = buck, U2 = XIAO, U3 = DRV8871 modul. S1 az előlapi, kisfeszültségű kézi vezérlő nyomógomb. A korábbi E0.1 alkatrészjelölések többségét a könnyebb követhetőségért megtartottuk; a kimaradó azonosítók nem beépítendő alkatrészek.

## 2. Bekötéslista

**Összeszereléshez elsőként ajánlott:** [Bekötési útmutató kezdőknek, alkatrészjelölésekkel és kipipálható csatlakozásokkal](bekotes-kezdoknek.md). Az alábbi tömör műszaki táblázat ugyanazt az E0.2 kapcsolást tartalmazza.

| Honnan | Hová | Vezeték / részlet |
|---|---|---|
| J1 középső + | F1 bemenet | Piros, 0,5 mm² Cu; polaritás műszerrel. |
| J1 külső − | GND csillagpont | Fekete, 0,5 mm² Cu. Az aljzat esetleges harmadik, kapcsolt érintkezője nincs bekötve. |
| F1 kimenet | D1 SB560 anód | F1 első próba 2 A; csak mérés után véglegesíthető, 3 A fölé tilos. |
| D1 katód (csík) | V12_F | Buck VIN+, U3 VM/VIN+, C1+, C2+, C3/C4 egyik lába, TVS1 katód, R1 egyik lába. D1 fordított polaritás elleni soros Schottky; hőmérsékletét mérni kell. |
| C1−, C2−, C3/C4 másik lába, TVS1 anód, R1 másik lába | GND | C1/C2 470 µF 35 V low-ESR (polaritás!), C3/C4 100 nF. C2/C4 és TVS1 fizikailag a driver VM/GND közelében, C1/C3 és R1 a buck bemeneténél. R1 = 1 kΩ / 0,6 W kisütő. |
| U1 VIN− / VOUT− | GND | Nem izolált buck. EN nincs bekötve (alapból aktív). |
| U1 VOUT+ (5 V, mérve) | D3 1N5819 anód | D3 katód → U2 5V/VBUS. D3 kötelező a külső 5 V útban, USB-visszatáplálás ellen. |
| U2 GND, U3 GND | GND | Közös referencia. Külön vastag motor-visszavezetés az elosztópontra; ne a XIAO-n keresztül. |
| U3 OUT1 / OUT2 | M1 két motorkivezetése | Sodrott 2 × 0,5 mm²; a felirat szerint, nem szín alapján. C5 100 nF / 50 V közvetlenül a motor két kapcsa között. Ne köss egyik motorvezetéket sem GND-re. |
| U2 D8 (GPIO7) | R8 1 kΩ → U3 IN1 | R10 10 kΩ IN1 → GND, fizikailag a driver mellett. |
| U2 D9 (GPIO8) | R9 1 kΩ → U3 IN2 | R11 10 kΩ IN2 → GND, fizikailag a driver mellett. |
| U2 D5 (GPIO6) | S1 nyomógomb egyik lába | R3 10 kΩ felhúzó 3V3-ra; S1 másik érintkezője GND. Nyomva LOW, elengedve HIGH. Nincs 12 V a gombon. |
| U2 3V3 / GND | M1 enkóder VCC / GND | **3,3 V**, C6 100 nF a VCC–GND között az enkódernél. Kiosztást az adatlap/PCB felirat alapján azonosítsd. |
| Enkóder A | R6 1 kΩ → U2 D3 (GPIO4) | R12 10 kΩ a GPIO oldalon 3V3-ra. |
| Enkóder B | R7 1 kΩ → U2 D4 (GPIO5) | R13 10 kΩ a GPIO oldalon 3V3-ra. |
| U2 D1 (GPIO2) | R4 220 Ω → IR LED anód | LED katód GND; TSAL6100, a rövid/lapos oldal helyett elsődlegesen adatlap + diódateszt. |
| U2 3V3 | R5 47 kΩ → RX_C | RX_C = IRR940-5F kollektor; emitter GND. R14 100 kΩ RX_C → GND. |
| RX_C | R15 1 kΩ → U2 D0 (GPIO1, ADC1) | C7 100 nF közvetlenül ADC–GND; sötétben a névleges osztó 2,24 V. |
| U2 D6 (GPIO43), D7 (GPIO44), D10 (GPIO9) | R16–R18 220 Ω → RGB R/G/B anódok | Közös katód GND. D6 bootkor röviden villoghat; nem motorjel. |
| U2 D2 (GPIO3) | nincs | Strapping pin, nem használandó külső fix fel-/lehúzással. |
| C8 100 nF | 3V3 ↔ GND | XIAO melletti opcionális helyi puffer, a modul saját kondenzátorain felül. |

A GPIO-kiosztás géppel feldolgozható formában: [electronics-pinmap.csv](electronics-pinmap.csv). A 12 mm gomb rövid megnyomásra időkorlátos kotrást indít, futáskor leállít, hibában nyugtáz; 8 s hosszan AP módot aktivál. A [firmware-spec.md](firmware-spec.md) írja le a részleteket. Nem vészleállító és nem fedélretesz.

## 3. Modulok és mechanikai elrendezés

![Szerelési és kábelezési vázlat](electronics-assembly.png)

- A PCB-tálca 94 × 67 mm, USB-kivágással; a 70 × 50 mm univerzális panel nem fér el rajta automatikusan minden modullal együtt. XIAO a jelenlegi USB-C nyílásban, külön tartón. Buck és jeloldali alkatrészek az elektronikai térben. DRV8871 közel a motorhoz, a forgó alkatrészektől fallal elválasztva, szerelhető, szellőző helyen. F1 egy zárt, 5 × 20 mm-es lengő biztosítéktartó a J1 pozitív vezetékében, a DC aljzathoz közel, tehermentesítve a kábelköteghez rögzítve. A házban nincs külön késesbiztosíték-fészek vagy rögzítőfurat. A DC aljzat helye x=301 mm, z=72 mm az oldalfalon; az elektronikai rekesz névleges belső mélysége 19,5 mm (y=197,5–217), a szerelőnyílás névlegesen 110 × 73 mm. A merevítések, fogózseb, kábelek és motorhajtás miatt a teljes tér nem szabad; a konkrét tartó külső méretét és hozzáférését fizikai próbával ellenőrizd. A rajz elhelyezési koncepció, **nem** mérethelyes furatsablon.
- A két kondenzátor, a lengő biztosítéktartó és a buck tényleges beépítési magasságát, kivezetéseit, vezeték-kihajlását ellenőrizni kell. Ne zsúfold a PETG-fal mellé a meleg alkatrészeket; ha nem fér, külön cserélhető rögzítő szükséges. A teljesítményágak saját vezetékeken, rögzített csatlakozókon menjenek.
- Javasolt bontható, egyértelműen kulcsolt csatlakozók: J_M motor 2 pólus, J_ENC 4 pólus, J_TX 2 pólus, J_RX 2 pólus, J_LED 4 pólus, J_BTN 2 pólus. A motor és a jelcsatlakozó ne legyen felcserélhető; 12 V és 3,3 V ne használjon azonos kulcsolható párt. Motor és táp legalább 3 A DC névleges csatlakozó, 0,5 mm²; jel 0,14–0,25 mm². Kábelek a szalagtól és fogaskerekektől távol, zsugorcsővel, tehermentesítve rögzítve. Motor/12 V és enkóder/optika külön nyomvonal, GND visszatérés az elosztóponton. Ne használj laza Dupont csatlakozót állandó motoráramra.
- A retesz elhagyása miatt sem a fedél nyitását, sem a csúszda leválását nem érzékeli a készülék. Az összes mozgó alkatrészhez való hozzáférést fix, szerszámmal eltávolítható burkolattal és megfelelő nyílásgeometriával kell megakadályozni. A meglévő CAD védettségét fizikailag ellenőrizni kell; az elérhető mozgó részeknél a burkolatot módosítani kell. Minden ürítés, leemelés, tisztítás és fedél eltávolítása előtt **húzd ki a DC tápcsatlakozót és USB-t, várd meg a teljes megállást**.
- A 94 × 67 mm PCB-tartó és a modulok fizikai illesztése még nem igazolt. A rajz nem furatsablon. A 120 mm magas P0.3 ház szerelőfedelének tartománya z=37–110 mm, a PCB-tartó mérete változatlan.

## 4. Működés és védelem

A biztosított, polaritásvédett V12_F közvetlenül táplálja a buckot és a DRV8871-et. A motor szoftveres leállításakor IN1 = IN2 = LOW, de a motorvezérlő táp alatt marad. Ez nem fizikai megszakítás. Resetkor vagy hibakor a motorparancs szűnik meg; mentett hiba és előző megszakadt motorfutás kézi nyugtázást igényel. Beüzemelés után hibamentes bootkor automatikus engedélyezés lehetséges, hálózatvesztés után a választható helyi optikai üzem új eseményre indulhat. Húzd ki a DC-t és az USB-t, mielőtt a készülékhez nyúlsz. USB csak programozás/szerviz esetén, kihúzott DC adapterrel; a firmware külön letiltott karbantartási üzemmódja szükséges, mielőtt DC-t újra csatlakoztatnál, mert a motorág állapotát már nem méri külön bemenet.

- F1 a kábel rövidzárlati túláramvédelme, nem elakadásérzékelő. DC-re minősített 5 × 20 mm-es betét, a rendelkezésre álló zárlati áramhoz megfelelő megszakítóképességgel, 12 V DC-re alkalmas, legalább 3 A-es tartóban. A 250 V AC jelölés önmagában nem igazolja a DC-alkalmasságot. Gyors vagy lomha kioldást indítási/terhelt áram, hőmérséklet és a gyártói idő–áram görbe alapján válassz. A 2 A első jelölt, a tápegység esetleges saját áramkorlátozása miatt nem garantált az olvadási idő; ne válts vakon 3 A-ra. A 12 V adapter legyen igazolt 3 A, zárlatvédett; a 2 A-nál nagyobb próbaterhelés nélkül is igazolni kell a tartós és induló áramot és hőmérsékletet.
- DRV8871 a TI szerint 6,5–45 V üzemi VM és 3,6 A csúcsú meghajtó, 3,3 V logika megfelelő (VIH min. 1,5 V). IN1/IN2 LOW/LOW = szabadonfutás/sleep; HIGH/LOW és LOW/HIGH két irány; HIGH/HIGH fékezés. Az előreirányt üres mechanikával ellenőrizd. Kezdetben csak előre, PWM 15–20 kHz, kis kitöltésről indulva, korlátozott futásidővel. Újraindításkor mindkettő LOW, még hálózat és optika előtt.
- A modulon lévő R_ILIM értéke nincs megadva a kereskedőnél. TI: I_TRIP [A] ≈ 64 / R_ILIM [kΩ], pl. 47 kΩ → 1,36 A tipikus (59–69 konstanssal kb. 1,26–1,47 A). Ez **nem** a motor igazolt névleges értéke. Első asztali próba szigorúan áramkorlátos labortápról; ellenőrizd a tényleges ellenállást, mérd meg a driver hűtését és a motor áramát terheléssel. Csak a szükséges és megengedett áramra állíts, az ILIM ellenállást csak az adott modul feltérképezése után módosítsd; ismeretlen vagy túl magas limitnél ne üzemeltesd véglegesen. A motor elakadását az enkóderrel és hardveres áramkorláttal együtt kell kezelni, a chip automatikus hibavisszatérésére nem hagyatkozunk. A tápegység bekapcsoláskor ne indítsa a motort.
- D1 fordított polaritás ellen, D3 az USB/külső tápútra. C1/C2 a tranzienseket puffereli, TVS1 a közös 12 V sín impulzusait korlátozza; 15 V standoff, kb. 24,4 V névleges csúcsclamp a gyártó tesztimpulzusánál. A TVS nem folyamatos energiaelnyelő: oszcilloszkóppal ellenőrizni kell motor lekapcsoláskor és PWM alatt. A buck szélesebb, 7–32 V bemenetű változat ezért javasolt; a 35 V kondenzátorok megfelelő feszültségtartalékot adnak. Motorfékezéskor és a táp csatlakoztatásakor a tényleges tranzienst mérni kell. R1 és D1 hőtermelése miatt távol a nyomtatott faltól.
- Az enkóder 3,3–5 V tápú a motor listázása alapján. Csak 3,3 V-t adj rá, és ellenőrizd mindkét kimenet 0/3,3 V tartományát. A hirdetés 22 impulzust említ motorfordulatonként (11 fázisonként), de a számolási konvenció és az áttétel csak becslés; forgásirány, A/B fázis, tényleges impulzus/áttétel, és impulzus/mm mechanikai mérésből. A két motorkapocs és négy enkóderjel pontos pin- és színsorrendje **nincs igazolva**. A motor kézhezvételekor szükség van az enkóder PCB/dugó két oldalának fotójára vagy gyártói kiosztásra. Addig ne köss 12 V-ot a hatpólusú dugó ismeretlen lábára.

## 5. Optika

Az IR LED (940 nm) 220 Ω-ról kiindulva hozzávetőleg 9–10 mA áramú (Vf méréstől függ). A fototranzisztor 940 nm-es, szűrt, a 1,6 mm-es apertúrák árnyékolják a szórt fényt. A teljes keskeny sugár vonala a P0.3 fogadó rámpa alsó síkjához közel fut. Az optika nem lézer és nem minősített biztonsági fényfüggöny.
- Sötétben RX_C körülbelül 2,24 V (47 kΩ / 100 kΩ osztó), fény hatására csökken. 1 kΩ soros és 100 nF ADC-szűrés; a sötét oldali RC névlegesen kb. 3,3 ms, ezért a LED állapotváltása után legalább 20 ms várás a kezdeti mérésnél. A 10 kΩ alternatív felhúzó csak akkor, ha a környezeti fény telítést okoz; ekkor az új sötét feszültséget/ADC tartományt ellenőrizd (kb. 3,0 V). A 3V3 és ADC legyen mért; kalibrálj a tényleges tartományban.
- A firmware adó KI/BE pármintákat vesz 20–20 ms-onként, állapotonként 5 ADC-minta átlagával, differenciaküszöbbel, hiszterézissel és állítható stabil jelszakasszal. A LED-panelek villogása/pulzusa ellen az ambient/differencia értékeket mérni kell kikapcsolt és bekapcsolt műhelyvilágításban, különböző színű, vékony 5–7 mm-es filament-szőnyeggel. Ha elég nagy elkülönülés nincs, a rámpa/optikai geometria módosítandó; nem emeljük a LED áramát közvetlen GPIO-ról. Bontott adó vagy vevő, fényt átengedő hulladék, csillanás vagy telítés téves érzékelést okozhat. Az adó/vevő megszakadását a firmware nem tudja minden esetben a valódi sugármegszakítástól megkülönböztetni. Fizikai bemérés szükséges.

## 6. Felügyelt bemérés sorrendje

1. Fotózd le / azonosítsd a motor hat érintkezőjét és a modul tényleges feliratait; a nyomógomb és RGB lábkiosztását folytonosságméréssel/adatlappal egyeztesd. Nyomtatott tartók próbája. Ellenőrizd a kábelek méretezését, kapcsok nyomatékát és a polaritást.
2. F1, D1 és U1 bekötése motormodul nélkül, labortáp kis áramlimittel. VIN és 5 V mérése, D3 után a XIAO feszültsége; Wi-Fi indulás alatti tápstabilitás. USB-t első körben külön, adapter kihúzva próbáld. Soha ne adj 5/12 V-ot a 3V3/GPIO lábakra.
3. Motormodul nélkül ellenőrizd a nyomógomb logikai állapotát, az IR-t, valamint reset és tápvesztés/visszatérés idején az IN1/IN2 LOW állapotot. Firmware engedélyezése nélkül ne legyen motorparancs. USB-programozási próba csak DC nélkül. Ha bármelyik hibás: megállás, javítás.
4. U3 és motor elkülönítve, áramkorlátos táp, mozgó tengelytől távol tartott kéz és kábel. Azonosítsd az előreirányt, enkóder A/B jelet szkóppal vagy számlálóval, üresjárati áramot/indítási csúcsot. A motor tengelyét ne fogd le tartósan, az elakadási próbát csak korlátozott energiával, rövid ideig és felügyelet mellett. A táp-, tranziensek és melegedés ellenőrzése.
5. Motor beépítve, szalag kézzel ellenőrizve, teljes burkolat felszerelve: rövid futások hulladék nélkül, majd valós hulladékkal. Folyamatos enkóderfigyelés, futásidő- és próbálkozáskorlát, motorhő/driverhő, optikai mérés. Stop után nem maradhat beszorult vagy szabadon futó szalag. A készülék leemelése és minden fedél eltávolítása kizárólag áramtalanítva történjen; ellenőrizd a teljes burkolat és nyílások hozzáférhetőségét.
6. Firmware hiba/reset/power-loss ellenőrzés, torlódás, eltömődés, lehúzóél, telítettség, kábelmozgás és tartós működés. Legalább több 8–10 órás **felügyelt** teszt különböző terheléssel a cél; amíg a kockázat/hozzáférés, leállás, áram/termikus viselkedés és a mechanika fizikai próbája nem igazolt, ne használd éjszakai felügyelet nélküli üzemben. Még sikeres felügyelt próba sem jelent ipari biztonságminősítést.

## 7. Ellenőrzött adatlapok / beszerzés

- [Seeed XIAO ESP32-S3 pinout és tápút](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/).
- [TI DRV8871 adatlap – logikai szintek, áramkorlátozás, tápvédelem](https://www.ti.com/lit/ds/symlink/drv8871.pdf); [HESTORE modul](https://www.hestore.hu/prod_10048030.html).
- [GA25-370 35 rpm enkóder, Drot Elektro](https://www.drot-elektro.hu/arduino-platform/232470-motor-sebessegvaltoval-es-forgo-enkoder-ga25-370-12v-35rpm.html); nincs megerősített vezeték-kiosztás vagy üzemi/elakadási áram.
- [ONPOW 12 mm NO](https://www.hestore.hu/prod_10037302.html) (jelszintű használatra; a tényleges kisáramú kontaktus bemérendő).
- [MINI560-PRO-5V](https://www.hestore.hu/prod_10049277.html), [P6SMBJ15A](https://www.hestore.hu/prod_10046889.html), [470 µF 35 V low ESR](https://www.hestore.hu/prod_10028485.html), [TSAL6100](https://www.hestore.hu/prod_10036187.html), [IRR940-5F](https://www.hestore.hu/prod_10041890.html).
- [Littelfuse: biztosítékválasztás (DC feszültség, zárlati áram, indulási áram)](https://www.littelfuse.com/products/fuses-overcurrent-protection/fuses).
- Teljes beszerzési lista: [BOM.md](BOM.md). A régebbi három szemléltető PNG rajz reprodukálható: `python3 tools/draw_electronics.py`. A jelenlegi dokumentáció logikai és számítási ellenőrzés, nem végleges kapcsolásmérés és nem PCB-gyártási terv.
