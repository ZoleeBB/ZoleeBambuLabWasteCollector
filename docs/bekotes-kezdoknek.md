# Bekötési útmutató lépésről lépésre – E0.2

**P0.3 mechanika · Seeed XIAO ESP32-S3 · 12 V DC · prototípus (2027-01-01)**

Ez a [kapcsolási rajzok](electronics.md) közérthető, ponttól pontig követhető változata, nem új kapcsolás. Az azonos cím alatti lábak elektromosan közös pontba kerülnek. A nyíl (`→`) soros bekötést jelent: a jel útjában álló alkatrész **két külön végére** kerül a két vezeték. Ne hidald át ellenállással vagy diódával jelölt alkatrészt. Az ellenállások és kerámia kondenzátorok irányfüggetlenek, az elektrolit kondenzátorok, diódák és LED-ek nem.

**Bekötéskor a 12 V-os adapter és az USB is legyen kihúzva.** Nincs fedélretesz: a motor a beüzemelést követően magától is indulhat. Csak 12 V SELV adapterrel, áramkorlátozott első próbával és burkolattal dolgozz; ha egy jelölés nem egyezik az alkatrészeddel, ne találgass.

**Külön próbanyákhoz:** [KiCad/PDF kapcsolási rajz és J10–J19 forrpontok részletes listája](probanyak-E02.md). Ez az útmutató továbbra is a teljes E0.2 áramkört, a külön kábelbe kerülő alkatrészeket is tartalmazza.

## 1. Alkatrészek és jelölésük

| Jel | Darab | Érték / típus |
|---|---:|---|
| J1 | 1 | Panel DC aljzat 5,5 × 2,1 mm, középső pozitív (méréssel igazolandó) |
| F1 | 1 | 5 × 20 mm, 2 A első jelölt; DC-alkalmas betét zárt lengő tartóban, végleges karakterisztika és érték mérés után, legfeljebb 3 A |
| D1 | 1 | SB560 Schottky dióda, 5 A / 60 V |
| D3 | 1 | 1N5819 Schottky dióda, 1 A / 40 V |
| TVS1 | 1 | P6SMBJ15A egyirányú TVS, 15 V |
| U1 | 1 | MINI560-PRO-5V, 7–32 V bemenet / 5 V kimenet |
| U2 | 1 | Seeed XIAO ESP32-S3 |
| U3 | 1 | DRV8871-MK motorvezérlő |
| M1 | 1 | GA25-370 12 V 35 rpm motor, beépített enkóderrel |
| S1 | 1 | ONPOW 12 mm nyomógomb, alaphelyzetben nyitott (NO) |
| IR_TX | 1 | TSAL-6100 940 nm infravörös adó LED |
| IR_RX | 1 | IRR940-5F fototranzisztor, infravörös vevő |
| RGB | 1 | 5 mm RGB LED, közös katódú (4 láb) |
| R1 | 1 | 1 kΩ / 0,6 W |
| R3 | 1 | 10 kΩ |
| R4 | 1 | 220 Ω |
| R5 | 1 | 47 kΩ |
| R6, R7, R8, R9 | 4 | 1 kΩ / 0,6 W |
| R10, R11, R12, R13 | 4 | 10 kΩ |
| R14 | 1 | 100 kΩ / 0,6 W |
| R15 | 1 | 1 kΩ / 0,6 W |
| R16, R17, R18 | 3 | 220 Ω |
| C1, C2 | 2 | 470 µF / 35 V low-ESR elektrolit |
| C3, C4, C5, C6, C7, C8 | 6 | 100 nF / 50 V X7R kerámia; C8 opcionális |

A BOM-ban ezekből több tartalékkal szerepel. A korábbi E0.1 terv megszűnt elemeinek jelöléseit (például R2 és D2) nem osztottuk újra. Az U2 panel D2 feliratú lába ettől független jelölés. Beszerzési linkek: [BOM](BOM.md).

## 2. Közös GND (0 V, negatív)

Készíts szilárd elosztópontot (csillagpontot), amelyhez az alábbiak külön vezetékekkel/megfelelő rézsínnel csatlakoznak. A vastag motor-visszavezetés **ne** a XIAO panelen keresztül haladjon.

- [ ] J1 DC aljzat külső (negatív) érintkezője
- [ ] U1 feszültségstabilizátor VIN− (IN−)
- [ ] U1 feszültségstabilizátor VOUT− (OUT−)
- [ ] U2 XIAO: GND
- [ ] U3 motorvezérlő: GND
- [ ] M1 **enkóder**: GND (nem a motor két tápkivezetésének egyike!)
- [ ] IR_TX adó LED katódja (K)
- [ ] IR_RX fototranzisztor emittere (E)
- [ ] RGB LED közös katódja (K)
- [ ] S1 gomb egyik NO érintkezője
- [ ] TVS1 anódja (csík nélküli vég)
- [ ] C1 negatív (−) lába
- [ ] C2 negatív (−) lába
- [ ] C3 egyik lába
- [ ] C4 egyik lába
- [ ] C6 egyik lába (az enkóder mellett)
- [ ] C7 egyik lába (közvetlenül a XIAO mellett)
- [ ] C8 egyik lába (opcionális, a XIAO mellett)
- [ ] R1 → biztosított 12 V (V12_F)
- [ ] R10 → U3 IN1 (az ellenállás a driver mellett)
- [ ] R11 → U3 IN2 (az ellenállás a driver mellett)
- [ ] R14 → IR_RX kollektor (RX_C)

**NEM GND:** M1 motor két teljesítménykivezetése és C5 egyik lába sem. Ezek az OUT1 és OUT2 között vannak.

## 3. DC 12 V – tápegység és biztosítás

### Nyers 12 V (J1 középső érintkező)
- [ ] J1 + → F1 biztosíték → D1 SB560 anód (csík nélküli vég).
- [ ] J1 − → közös GND (2. fejezet).
- [ ] Ha az aljzaton harmadik, kapcsolt érintkező van, üresen hagyjuk.

### Biztosított és polaritásvédett 12 V (V12_F)
A D1 csíkkal jelölt **katódja** az elosztási pont. Feszültsége a dióda esése miatt valamivel 12 V alatt lehet.
- [ ] D1 katód → U1 VIN+ (IN+).
- [ ] D1 katód → U3 VM / VIN+.
- [ ] D1 katód → C1 +; C1 − → GND, U1 közelében.
- [ ] D1 katód → C2 +; C2 − → GND, U3 közelében.
- [ ] D1 katód → C3 → GND (U1 mellett).
- [ ] D1 katód → C4 → GND (U3 mellett).
- [ ] D1 katód → TVS1 katód (csíkos vég); TVS1 anód → GND (U3 mellett).
- [ ] D1 katód → R1 → GND (U1 mellett, a műanyagtól távol).

A 12 V és a motor teljesítményágában 0,5 mm² rézvezetéket használj. A jelágakhoz 0,14–0,25 mm² vezeték javasolt. Az 5 × 20 mm-es zárt lengő biztosítéktartó a J1 középső (+) érintkező és D1 közé kerül, J1-hez minél közelebb. A tartó és betét DC-alkalmasságát, megszakítóképességét, a tartó legalább 3 A-es terhelhetőségét és a saját tartó külső méretét ellenőrizd. Rögzítsd tehermentesítve a kábelköteghez, távol a forgó alkatrészektől; ne húzza a DC aljzatot. A biztosítékot kizárólag leválasztott DC és USB mellett cseréld.

## 4. 5 V – a XIAO táplálása

- [ ] U1 VOUT+ (OUT+, multiméterrel ellenőrzött 5 V) → D3 1N5819 anód.
- [ ] D3 katód (csíkos vég) → U2 XIAO **5V/VBUS** feliratú lába.
- [ ] U1 VIN− és VOUT−, U2 GND → közös GND.
- [ ] U1 EN, ha van: nem kötjük be (alapból engedélyezett típus).

A D3 a külső 5 V táp visszatáplálását gátolja; nem helyettesíti a DC leválasztását. USB feltöltéshez húzd ki J1-et. A XIAO 5 V lábára 12 V-ot, a 3V3 lábára 5 V-ot sem szabad kötni.

## 5. Közös 3,3 V (U2 XIAO 3V3)

- [ ] U2 3V3 → M1 enkóder VCC (3,3 V).
- [ ] U2 3V3 → C6 → GND (enkóder mellett).
- [ ] U2 3V3 → C8 → GND (opcionális, XIAO mellett).
- [ ] U2 3V3 → R3 → U2 D5 / GPIO6 (gomb jel).
- [ ] U2 3V3 → R5 → IR_RX kollektor (RX_C).
- [ ] U2 3V3 → R12 → U2 D3 / GPIO4 (R6 ESP felőli végén).
- [ ] U2 3V3 → R13 → U2 D4 / GPIO5 (R7 ESP felőli végén).

## 6. Motorvezérlő (U3 DRV8871-MK) és DC motor (M1)

- [ ] U3 VM / VIN+ → V12_F.
- [ ] U3 GND → közös GND.
- [ ] U3 IN1 → R8 → U2 D8 (GPIO7); IN1 → R10 → GND.
- [ ] U3 IN2 → R9 → U2 D9 (GPIO8); IN2 → R11 → GND.
- [ ] U3 OUT1 → M1 első motor kapocs.
- [ ] U3 OUT2 → M1 második motor kapocs.
- [ ] M1 első motor kapocs → C5 → M1 második motor kapocs (100 nF közvetlenül a motornál).
- [ ] Ha a modul ILIM / áramkorlátja elérhető: a gyári ellenállás értékét mérd meg, és az [elektronikai terv](electronics.md#4-működés-és-védelem) szerint ellenőrizd. Ne adj ide 12 V-ot és ne szerelj be találomra ellenállást.

A motornak nincs állandó + és GND lába: a driver váltja a polaritást. A helyes forgásirányt kis teljesítményű, áramkorlátos próbával és a firmware iránybeállításával igazold.

## 7. A motor enkódere (M1 külön négy jelvezetéke)

- [ ] Enkóder VCC → U2 3V3.
- [ ] Enkóder GND → közös GND.
- [ ] Enkóder A → R6 → U2 D3 (GPIO4). U2 D3 → R12 → 3V3.
- [ ] Enkóder B → R7 → U2 D4 (GPIO5). U2 D4 → R13 → 3V3.
- [ ] C6 az enkóder VCC és GND között, a szenzor közelében.

**A hatpólusú motorcsatlakozó pontos sorrendje és vezetékszínei még nem igazoltak.** Két motorvezeték és négy enkódervezeték található rajta. Csak a motor/PCB felirata vagy hiteles adatlap alapján azonosítsd őket; az enkóder kimeneteit 3,3 V-os táp mellett mérni kell. Addig ne csatlakoztasd a hatpólusú dugót.

## 8. Infrakapu adó (IR_TX)

- [ ] U2 D1 (GPIO2) → R4 (220 Ω) → TSAL-6100 LED anód (A).
- [ ] TSAL-6100 LED katód (K) → közös GND.

Diódateszttel és adatlappal azonosítsd a lábakat. A 940 nm fény szabad szemmel nem feltétlenül látható; ettől még nem hibás az adó. Ne nézz közelről közvetlenül bele.

## 9. Infrakapu vevő (IR_RX)

Az RX_C egy **közös forrasztási pont**, nem ESP láb.
- [ ] IRR940-5F fototranzisztor emitter (E) → GND.
- [ ] IRR940-5F fototranzisztor kollektor (C) → RX_C.
- [ ] 3V3 → R5 (47 kΩ) → RX_C.
- [ ] RX_C → R14 (100 kΩ) → GND.
- [ ] RX_C → R15 (1 kΩ) → U2 D0 (GPIO1, ADC).
- [ ] U2 D0 → C7 (100 nF) → GND (közvetlenül a XIAO-nál).

A két ellenállásos osztó miatt sötétben névlegesen kb. 2,24 V van RX_C-n. A fény hatására csökken. A fizikai adó/vevő lábkiosztását a konkrét alkatrész adatlapja alapján állapítsd meg; az anód/katód nem azonos a kollektor/emitter jelöléssel.

## 10. RGB LED (közös katódú)

- [ ] U2 D6 (GPIO43) → R16 (220 Ω) → piros (R) anód.
- [ ] U2 D7 (GPIO44) → R17 (220 Ω) → zöld (G) anód.
- [ ] U2 D10 (GPIO9) → R18 (220 Ω) → kék (B) anód.
- [ ] RGB LED közös katód (K) → GND.

Mindhárom színhez saját soros ellenállás kell. A négy láb sorrendjét adatlappal vagy áramkorlátozott diódateszttel állapítsd meg; közös anódos LED nem helyettesíti változtatás nélkül.

## 11. Nyomógomb (S1)

- [ ] S1 egyik NO érintkező → U2 D5 (GPIO6).
- [ ] S1 másik NO érintkező → GND.
- [ ] U2 3V3 → R3 (10 kΩ) → U2 D5.
- [ ] Ha több érintkezős a gomb, csak a nyomáskor záró párt használd (folytonosságméréssel).

A gombon nincs 12 V. Elengedve a jel HIGH, lenyomva LOW. Nem vészleállító.

## 12. XIAO ESP32-S3 (U2) – minden külső láb egy helyen

| Panel felirata | GPIO | Pontos bekötés |
|---|---:|---|
| 5V/VBUS | – | U1 OUT+ → D3 anód/katód → 5V |
| GND | – | közös GND |
| 3V3 | – | 5. fejezet szerinti 3,3 V elosztás |
| D0 | 1 | R15 → RX_C; C7 → GND |
| D1 | 2 | R4 → IR LED anód |
| D2 | 3 | **Nincs bekötve** (bootstrapping láb) |
| D3 | 4 | R6 → enkóder A; R12 → 3V3 |
| D4 | 5 | R7 → enkóder B; R13 → 3V3 |
| D5 | 6 | S1 → GND; R3 → 3V3 |
| D6 | 43 | R16 → piros LED |
| D7 | 44 | R17 → zöld LED |
| D8 | 7 | R8 → driver IN1 |
| D9 | 8 | R9 → driver IN2 |
| D10 | 9 | R18 → kék LED |

USB-C: programozás/szerviz, leválasztott J1 mellett. A panel egyéb forrasztási pontjai, akkucsatlakozása, reset/boot pontjai és nem felsorolt lábai ebben a kapcsolásban üresen maradnak.

## 13. Mielőtt először áramot adsz

- [ ] Minden alkatrész értékét, polaritását és csatlakozóját ellenőrizted; különösen D1, D3, TVS1, C1/C2 és az optika.
- [ ] Áramtalanítva folytonosságméréssel ellenőrizted az elosztási pontokat és a két gombérintkezőt, nincs közvetlen rövidzár a tápsínek között.
- [ ] Motor és enkóder még nincs csatlakoztatva. Áramkorlátos labortápról ellenőrizted U1 5 V kimenetét, majd áramtalanítva csatlakoztattad U2-t; bekapcsolva megmérted a 3V3 sínt.
- [ ] A motoráramot, ILIM értéket, enkóder kiosztást/jelszintet és optikai vevőt bemérted a [részletes próbaterv](electronics.md#6-felügyelt-bemérés-sorrendje) szerint.
- [ ] Rögzítetted a kábeleket, szigetelted a csatlakozásokat; a védőburkolat minden mozgó részt elzár.
- [ ] Csak a felügyelt, áramkorlátos és mechanikai próbák után engedélyezted a motort a webfelületen.

Az útmutató ugyanazt a kapcsolást írja le, mint az alábbi rajzok. Az alkatrész lábsorrendjét nem szabad a rajzon elfoglalt helyéből következtetni.

![Tápellátás](electronics-power.png)

![Jelvezetékek](electronics-signals.png)

![Szerelési vázlat](electronics-assembly.png)
