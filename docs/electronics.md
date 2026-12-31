# Elektronika – E0.1 kapcsolási és szerelési terv a P0.2 mechanikához

2026-12-31 · **Prototípus, még nem bemért vagy biztonságminősített készülék.** A meglévő 3MF nem tartalmazza a most javasolt kapcsolók tartóit; a kapcsolási tervet az alkatrészekkel és a próbadarabokkal kell ellenőrizni. Csak 12 V SELV adapterrel, felügyelet mellett próbáld. Nincs 230 V a készülékben.

## 1. Kapcsolási rajzok

![Tápellátás és fedélretesz](electronics-power.png)

![Vezérlés, optika és enkóder](electronics-signals.png)

A rajzok az azonos nevű hálózatokat összekötöttnek tekintik. J1 a DC aljzat, U1 a buck, U2 a XIAO, U3 a DRV8871 modul, U4 a PC817/LTV817. K1 két váltóérintkezős, **monostabil** relé. Az érintkezők nyugalmi állapotban értendők; COM/NO/NC az adott relé adatlapjáról azonosítandó, nem a tok felülnézetéből. S1–S7 szabad állapotban nyitott (COM–NO), a felszerelt védőelem nyomja meg őket. S8 az előlapi engedélyező nyomógomb (ARM), nem közvetlen motorindítás.

## 2. Bekötéslista

| Honnan | Hová | Vezeték / részlet |
|---|---|---|
| J1 középső + | F1 bemenet | Piros, 0,5 mm² Cu; polaritás műszerrel. |
| J1 külső − | GND csillagpont | Fekete, 0,5 mm² Cu. Az aljzat esetleges harmadik, kapcsolt érintkezője nincs bekötve. |
| F1 kimenet | D1 SB560 anód | F1 első próba 2 A; csak mérés után véglegesíthető, 3 A fölé tilos. |
| D1 katód (csík) | V12_F | K1B COM, S1 COM, buck VIN+, C1+, TVS1 katód. D1 fordított polaritás elleni soros Schottky; hőmérsékletét mérni kell. |
| S1 NO | S2 COM | Elülső tető → hátsó tető. |
| S2 NO | S3 COM | Hátsó tető → hajtásfedél. |
| S3 NO | S4 COM | Hajtásfedél → hátsó tengelyfedél. |
| S4 NO | S5 COM | Hátsó tengelyfedél → lánczáró nyílás fedél. |
| S5 NO | S6 COM | Lánczáró nyílás → elektronikai fedél. |
| S6 NO | S7 COM | Elektronikai fedél → csúszda jelenlétkapcsoló. |
| S7 NO | G12 | S8 egyik lába, K1A COM. |
| S8 másik lába + K1A NO | K_COIL | K1 tekercs +; D2 (1N5819) katód. |
| K1 tekercs −, D2 anód | GND | Szabadonfutó dióda közvetlenül a tekercsnél; a relé ejtési idejét mérni kell. |
| K1B NO | VM | U3 VM/VIN+, C2+, C4 egyik lába, TVS2 katód, R1 és R2 egyik lába. K1A/B NC szigetelten szabadon. |
| C1−, C2−, C3 egyik lába, C4 másik lába, TVS1/2 anód, R1 másik lába | GND | C1/C2 470 µF 35 V low-ESR (polaritás!), C3 és C4 100 nF. C3 a V12_F és GND között, C4 VM és GND között. R1 = 1 kΩ / 0,6 W kisütő. |
| U1 VIN− / VOUT− | GND | Nem izolált buck. EN nincs bekötve (alapból aktív). |
| U1 VOUT+ (5 V, mérve) | D3 1N5819 anód | D3 katód → U2 5V/VBUS. D3 kötelező a külső 5 V útban, USB-visszatáplálás ellen. |
| U2 GND, U3 GND | GND | Közös referencia. Külön vastag motor-visszavezetés az elosztópontra; ne a XIAO-n keresztül. |
| U3 OUT1 / OUT2 | M1 két motorkivezetése | Sodrott 2 × 0,5 mm²; a felirat szerint, nem szín alapján. C5 100 nF / 50 V közvetlenül a motor két kapcsa között. Ne köss egyik motorvezetéket sem GND-re. |
| U2 D8 (GPIO7) | R8 1 kΩ → U3 IN1 | R10 10 kΩ IN1 → GND, fizikailag a driver mellett. |
| U2 D9 (GPIO8) | R9 1 kΩ → U3 IN2 | R11 10 kΩ IN2 → GND, fizikailag a driver mellett. |
| VM | R2 2,2 kΩ / 0,6 W → U4 LED anód (1) | U4 katód (2) → GND. |
| U4 kollektor (4) | U2 D5 (GPIO6) | R3 10 kΩ → 3V3; az emitter (3) GND. LOW = VM jelen; HIGH = nincs VM vagy hiba. Nem független, minősített kontaktus-visszajelzés. |
| U2 3V3 / GND | M1 enkóder VCC / GND | **3,3 V**, C6 100 nF a VCC–GND között az enkódernél. Kiosztást az adatlap/PCB felirat alapján azonosítsd. |
| Enkóder A | R6 1 kΩ → U2 D3 (GPIO4) | R12 10 kΩ a GPIO oldalon 3V3-ra. |
| Enkóder B | R7 1 kΩ → U2 D4 (GPIO5) | R13 10 kΩ a GPIO oldalon 3V3-ra. |
| U2 D1 (GPIO2) | R4 220 Ω → IR LED anód | LED katód GND; TSAL6100, a rövid/lapos oldal helyett elsődlegesen adatlap + diódateszt. |
| U2 3V3 | R5 47 kΩ → RX_C | RX_C = IRR940-5F kollektor; emitter GND. R14 100 kΩ RX_C → GND. |
| RX_C | R15 1 kΩ → U2 D0 (GPIO1, ADC1) | C7 100 nF közvetlenül ADC–GND; sötétben a névleges osztó 2,24 V. |
| U2 D6 (GPIO43), D7 (GPIO44), D10 (GPIO9) | R16–R18 220 Ω → RGB R/G/B anódok | Közös katód GND. D6 bootkor röviden villoghat; nem motorjel. |
| U2 D2 (GPIO3) | nincs | Strapping pin, nem használandó külső fix fel-/lehúzással. |
| C8 100 nF | 3V3 ↔ GND | XIAO melletti opcionális helyi puffer, a modul saját kondenzátorain felül. |

A GPIO-kiosztás géppel feldolgozható formában: [electronics-pinmap.csv](electronics-pinmap.csv). A helyi 12 mm gomb szerepét E0.1-ben ARM-ra változtatjuk. A kézi léptetés / hiba nyugtázása az ellenőrzött helyi HTTP/MQTT vezérlésből történik. Új külön kézi gomb csak a CAD és a szabad lábak újbóli egyeztetése után.

## 3. Modulok és mechanikai elrendezés

![Szerelési és kábelezési vázlat](electronics-assembly.png)

- A PCB-tálca 94 × 67 mm, USB-kivágással; a 70 × 50 mm univerzális panel nem fér el rajta automatikusan minden modullal együtt. XIAO a jelenlegi USB-C nyílásban, külön tartón. Buck és jeloldali alkatrészek az elektronikai térben. DRV8871 közel a motorhoz, a forgó alkatrészektől fallal elválasztva, szerelhető, szellőző helyen. A biztosítéktartót és relét az aljzathoz közel, szigetelt rögzítőpanelen kell elhelyezni. A rajz elhelyezési koncepció, **nem** mérethelyes furatsablon.
- A K1 Finder 40.52.9.012.0000, a két kondenzátor, a fuse és a buck tényleges beépítési magasságát, kivezetéseit, vezeték-kihajlását ellenőrizni kell. Ne zsúfold a PETG-fal mellé a meleg alkatrészeket; ha nem fér, külön cserélhető külső burkolat szükséges (a jelenlegi 3MF-et nem módosítottuk). Ne forrassz próbanyákra nagyáramú ágat vékony összekötő fóliával; a teljesítményágak saját vezetékeken, rögzített csatlakozókon menjenek.
- Javasolt bontható, egyértelműen kulcsolt csatlakozók: J_M motor 2 pólus, J_ENC 4 pólus, J_TX 2 pólus, J_RX 2 pólus, J_LED 4 pólus, J_ARM 2 pólus, J_GUARD szakaszonként 2 pólus. A motor és a jelcsatlakozó ne legyen felcserélhető; 12 V és 3,3 V ne használjon azonos kulcsolható párt. Motor és táp legalább 3 A DC névleges csatlakozó, 0,5 mm²; jel 0,14–0,25 mm². A laza vezetékeket a szalagtól és fogaskerekektől távol, zsugorcsővel, tehermentesítve rögzítsd. Motor/12 V és enkóder/optika külön nyomvonal, GND visszatérés az elosztóponton. Ne használj laza Dupont csatlakozót állandó motoráramra.
- A mikrokapcsolókat a tartály álló falára kell rögzíteni, a fedelek csak benyomják a karjukat, kábel nem megy a levehető fedélre. Az összes megnyitható hozzáférésre (hat fedél + illesztési pont) készüljön tartó a kapcsoló kézhezvétele után. S7 a meglévő csúszda falának jelenlétét érzékeli a fogadó adapteren; nincs csúszdára ragasztott vezeték vagy külön elektromos kötés. El kell kerülni, hogy a nyomógomb véletlenül benyomódjon vagy a szalag elérhető legyen az illesztésnél/markolatnál. Ellenőrizni kell az összes nyílás tényleges benyúlási lehetőségét; ha hozzáférhető a mozgó szalag, fix védőelem vagy további mechanikai módosítás kell. A mikrokapcsolós megoldás önmagában nem ujjvédő.
- A kapcsolók, relé és csatlakozók végleges mechanikai illesztése még nem készült el, ezért a teljes 3MF nyomtatását a próba utánra hagyd. Ürítéshez, szereléshez, dugulás kézi eltávolításához: **húzd ki a DC tápcsatlakozót, USB-t is, várd meg a teljes megállást**.

## 4. Működés és védelem

K1 öntartó kontaktusa csak zárt S1–S7 mellett kap tápot. ARM gombbal élesíthető, majd a gomb elengedése után K1A tartja a tekercset. Bármely fedél nyitása, a tartály leemelése vagy a lánc megszakadása elejti a relét, és K1B megszakítja a driver VM ágát. A XIAO tovább működik (ha van 12 V vagy USB), naplózhatja a jelvesztést. A fedél visszazárása önmagában nem élesít; ARM szükséges, majd a firmware-beli explicit nyugtázás. A VM kondenzátor és mechanikai tehetetlenség miatt **nem állítjuk, hogy a leállás azonnali**; R1 elméleti időállandója 0,47 s csak a 470 µF pufferrel, az optó sem hiteles biztonsági visszajelzés. Mérni kell a teljes leállási időt; a védőelem ne legyen nyitható úgy, hogy előbb hozzáérhess a még mozgó szerkezethez. Egyetlen általános célú relé/mikrokapcsoló-sor nem biztonsági relé; beragadt gomb/relé, megszorult kapcsoló vagy zárlatos kábel hibáját nem mind érzékeli. Szervizhez mindig fizikailag áramtalanítani kell.

- F1 a kábel rövidzárlati túláramvédelme, nem elakadásérzékelő. A 2 A első jelölt, a tápegység esetleges saját áramkorlátozása miatt nem garantált az olvadási idő; ne válts vakon 3 A-ra. A 12 V adapter legyen igazolt 3 A, zárlatvédett; a 2 A-nál nagyobb próbaterhelés nélkül is igazolni kell a tartós és induló áramot és hőmérsékletet.
- DRV8871 a TI szerint 6,5–45 V üzemi VM és 3,6 A csúcsú meghajtó, 3,3 V logika megfelelő (VIH min. 1,5 V). IN1/IN2 LOW/LOW = szabadonfutás/sleep; HIGH/LOW és LOW/HIGH két irány; HIGH/HIGH fékezés. Az előreirányt üres mechanikával ellenőrizd. Kezdetben csak előre, PWM 15–20 kHz, kis kitöltésről indulva, korlátozott futásidővel. Újraindításkor mindkettő LOW, még hálózat és optika előtt.
- A modulon lévő R_ILIM értéke nincs megadva a kereskedőnél. TI: I_TRIP [A] ≈ 64 / R_ILIM [kΩ], pl. 47 kΩ → 1,36 A tipikus (59–69 konstanssal kb. 1,26–1,47 A). Ez **nem** a motor igazolt névleges értéke. Első asztali próba szigorúan áramkorlátos labortápról; ellenőrizd a tényleges ellenállást, mérd meg a driver hűtését és a motor áramát terheléssel. Csak a szükséges és megengedett áramra állíts, az ILIM ellenállást csak az adott modul feltérképezése után módosítsd; ismeretlen vagy túl magas limitnél ne üzemeltesd véglegesen. A motor elakadását az enkóderrel és hardveres áramkorláttal együtt kell kezelni, a chip automatikus hibavisszatérésére nem hagyatkozunk. A tápegység bekapcsoláskor ne indítsa a motort.
- D1 fordított polaritás ellen, D2 a relétekercs induktív csúcsaira, D3 az USB/külső tápútra. C1/C2 a tranzienseket puffereli, TVS1/2 a két 12 V sín impulzusait korlátozza; 15 V standoff, kb. 24,4 V névleges csúcsclamp a gyártó tesztimpulzusánál. A TVS nem folyamatos energiaelnyelő: oszcilloszkóppal ellenőrizni kell motor lekapcsoláskor és PWM alatt. A buck szélesebb, 7–32 V bemenetű változat ezért javasolt; a 35 V kondenzátorok megfelelő feszültségtartalékot adnak. Motorfékezéskor/relékapcsoláskor a tényleges tranzienst mérni kell. R1 és D1 hőtermelése miatt távol a nyomtatott faltól.
- A PC817/LTV817 VM érzékelőnél 12 V esetén kb. 4,9 mA LED-áram, 24,4 V tranzienstűrésnél kb. 10,5 mA, R2 kb. 0,25 W (0,6 W választva). A 10 kΩ felhúzó 0,33 mA-t igényel, 5 mA mellett a listázott CTR elegendő. A motorág tápjelén alapuló engedélyezés nem kétcsatornás biztonsági visszajelzés.
- Az enkóder 3,3–5 V tápú a motor listázása alapján. Csak 3,3 V-t adj rá, és ellenőrizd mindkét kimenet 0/3,3 V tartományát. A hirdetés 22 impulzust említ motorfordulatonként (11 fázisonként), de a számolási konvenció és az áttétel csak becslés; forgásirány, A/B fázis, tényleges impulzus/áttétel, és impulzus/mm mechanikai mérésből. A két motorkapocs és négy enkóderjel pontos pin- és színsorrendje **nincs igazolva**. A motor kézhezvételekor szükség van az enkóder PCB/dugó két oldalának fotójára vagy gyártói kiosztásra. Addig ne köss 12 V-ot a hatpólusú dugó ismeretlen lábára.

## 5. Optika

Az IR LED (940 nm) 220 Ω-ról kiindulva hozzávetőleg 9–10 mA áramú (Vf méréstől függ). A fototranzisztor 940 nm-es, szűrt, a 1,6 mm-es apertúrák árnyékolják a szórt fényt. A teljes keskeny sugár vonala a P0.2 fogadó rámpa alsó síkjához közel fut. Az optika nem lézer és nem minősített biztonsági fényfüggöny.
- Sötétben RX_C körülbelül 2,24 V (47 kΩ / 100 kΩ osztó), fény hatására csökken. 1 kΩ soros és 100 nF ADC-szűrés; a sötét oldali RC névlegesen kb. 3,3 ms, ezért a LED állapotváltása után legalább 20 ms várás a kezdeti mérésnél. A 10 kΩ alternatív felhúzó csak akkor, ha a környezeti fény telítést okoz; ekkor az új sötét feszültséget/ADC tartományt ellenőrizd (kb. 3,0 V). A 3V3 és ADC legyen mért; kalibrálj a tényleges tartományban.
- Adó KI/BE párminták, több különböző fázisú minta, medián/szűrés és hiszterézis. A LED-panelek villogása/pulzusa ellen az ambient/differencia értékeket mérni kell kikapcsolt és bekapcsolt műhelyvilágításban, különböző színű, vékony 5–7 mm-es filament-szőnyeggel. Ha elég nagy elkülönülés nincs, a rámpa/optikai geometria módosítandó; nem emeljük a LED áramát közvetlen GPIO-ról. Bontott adó vagy vevő, fényt átengedő hulladék, csillanás vagy telítés hibát okozhat; az ilyen jelre a firmware nem jelezhet automatikusan szabad utat.

## 6. Felügyelt bemérés sorrendje

1. Fotózd le / azonosítsd a motor hat érintkezőjét és a modul tényleges feliratait; a relé, mikrokapcsolók és RGB lábkiosztását folytonosságméréssel/adatlappal egyeztesd. Nyomtatott tartók próbája. Ellenőrizd a kábelek méretezését, kapcsok nyomatékát és a polaritást.
2. F1, D1 és U1 bekötése motormodul nélkül, labortáp kis áramlimittel. VIN és 5 V mérése, D3 után a XIAO feszültsége; Wi-Fi indulás alatti tápstabilitás. USB-t első körben külön, adapter kihúzva próbáld. Soha ne adj 5/12 V-ot a 3V3/GPIO lábakra.
3. K1/S1–S8 áramkör motor nélkül: minden kapcsolót külön bonts, kábelszakadást szimulálj bontott csatlakozóval; K1 ejtsen el, VM csökkenjen. Visszazárás után ne húzzon be ARM nélkül. Tápvesztés/visszatérés, ARM nyomva tartása (korlát feltárása), USB-only és ESP reset; ellenőrizd az IN1/IN2 LOW állapotot. Ha bármelyik hibás: megállás, javítás.
4. U3 és motor elkülönítve, áramkorlátos táp, mozgó tengelytől távol tartott kéz és kábel. Azonosítsd az előreirányt, enkóder A/B jelet szkóppal vagy számlálóval, üresjárati áramot/indítási csúcsot. A motor tengelyét ne fogd le tartósan, az elakadási próbát csak korlátozott energiával, rövid ideig és felügyelet mellett. A táp-, tranziensek és melegedés ellenőrzése.
5. Motor beépítve, szalag kézzel ellenőrizve, teljes burkolat felszerelve: rövid futások hulladék nélkül, majd valós hulladékkal. Folyamatos enkóderfigyelés, futásidő- és próbálkozáskorlát, motorhő/driverhő, optikai mérés. Stop után nem maradhat beszorult vagy szabadon futó szalag. Nyitási és leemelési reteszt biztonságos távolságból próbáld.
6. Firmware hiba/reset/power-loss ellenőrzés, torlódás, eltömődés, lehúzóél, telítettség, kábelmozgás és tartós működés. Legalább több 8–10 órás **felügyelt** teszt különböző terheléssel a cél; amíg a kockázat/hozzáférés, leállás, áram/termikus viselkedés és a mechanika fizikai próbája nem igazolt, ne használd éjszakai felügyelet nélküli üzemben. Még sikeres felügyelt próba sem jelent ipari biztonságminősítést.

## 7. Ellenőrzött adatlapok / beszerzés

- [Seeed XIAO ESP32-S3 pinout és tápút](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/).
- [TI DRV8871 adatlap – logikai szintek, áramkorlátozás, tápvédelem](https://www.ti.com/lit/ds/symlink/drv8871.pdf); [HESTORE modul](https://www.hestore.hu/prod_10048030.html).
- [GA25-370 35 rpm enkóder, Drot Elektro](https://www.drot-elektro.hu/arduino-platform/232470-motor-sebessegvaltoval-es-forgo-enkoder-ga25-370-12v-35rpm.html); nincs megerősített vezeték-kiosztás vagy üzemi/elakadási áram.
- [Finder 40.52 monostabil 12 V](https://www.hestore.hu/prod_10046841.html); [40-es sorozat adatlap](https://www.hestore.hu/prod_getfile.php?id=8549). 12 V tekercs: kb. 220 Ω, 55 mA; az 8 A / 30 V DC adat rezisztív DC1 terhelésre vonatkozik. A puffer bekapcsolási csúcsa és lekapcsolási tranziense miatt külön fizikai minősítés szükséges.
- [Omron D2F-L-A](https://www.hestore.hu/prod_10032986.html), [ONPOW 12 mm NO](https://www.hestore.hu/prod_10037302.html), [LTV817/PC817](https://www.hestore.hu/prod_10026029.html).
- [MINI560-PRO-5V](https://www.hestore.hu/prod_10049277.html), [P6SMBJ15A](https://www.hestore.hu/prod_10046889.html), [470 µF 35 V low ESR](https://www.hestore.hu/prod_10028485.html), [TSAL6100](https://www.hestore.hu/prod_10036187.html), [IRR940-5F](https://www.hestore.hu/prod_10041890.html).
- Teljes beszerzési lista: [BOM.md](BOM.md). A rajzok reprodukálhatóak: `python3 tools/draw_electronics.py`. A jelenlegi dokumentáció logikai és számítási ellenőrzés, nem végleges kapcsolásmérés és nem PCB-gyártási terv.
