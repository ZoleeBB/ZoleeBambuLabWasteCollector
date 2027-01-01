# E0.2 – a próbanyák kapcsolási rajza és kábelkötege

**2027-01-01 · Zolee Bambu Lab Waste Collector · prototípus**

- [Szabványos kapcsolási rajz, A4 PDF](../electronics/Zolee_WasteCollector_E02_probanyak.pdf)
- [Szerkeszthető KiCad kapcsolási rajz](../electronics/Zolee_WasteCollector_E02_probanyak.kicad_sch) (KiCad 10.0.8-cal megnyitva/exportálva)
- A teljes E0.2 áramkör működési és mérési leírása: [elektronika](electronics.md) · [kezdő bekötési útmutató](bekotes-kezdoknek.md).

Ez **csak a passzív alkatrészek próbanyákja**, nem új áramkör, nem kész PCB-layout és nem a teljes kábelköteg rajza. A sorosan beiktatott alkatrészek a kábelkötegben maradnak; egyik sem hagyható ki vagy hidalható át. A modulok és érzékelők külön szerelve, vezetékekkel csatlakoznak. A forrpontcsoportok J10–J19 új, kizárólag erre a nyákra vonatkozó jelölések; nem a modulok gyári csatlakozószámai.

## 1. Mit ültess a nyákra?

| Pozíció | Érték | Megjegyzés |
|---|---|---|
| R1 | 1 kΩ / 0,6 W | 12 V kisütő, melegedését ellenőrizd |
| R3, R10, R11, R12, R13 | 10 kΩ | Gomb, motorvezérlő és enkóder fel-/lehúzók |
| R5 | 47 kΩ | IR-vevő felhúzó |
| R14 | 100 kΩ / 0,6 W | IR-vevő osztó |
| C1, C2 | 470 µF / 35 V, low-ESR | Elektrolit; + a V12_F felé |
| C3, C4, C7 | 100 nF / 50 V X7R | Kerámia |
| C8 | 100 nF / 50 V X7R | Opcionális, KiCad rajzon alapból DNP |
| TVS1 | P6SMBJ15A, egyirányú, SMB | Katód (csík) V12_F, anód GND |

Összesen 15 passzív alkatrészpozíció (C8 nélkül 14 beültetendő) és 29 számozott forrpont. A TVS1 szabványos egyirányú zéner-/TVS-szimbólummal rajzolva. C1/C2 és TVS1 polaritása kötelező. A forrpontok a KiCadben általános egy soros csatlakozószimbólummal és furatos forrasztható vezeték-footprintekkel szerepelnek. A javasolt ellenállás- és kerámiakondenzátor-footprintek méretét a tényleges alkatrészekkel ellenőrizd. C1/C2 footprintje szándékosan nincs kiválasztva, a tényleges lábtávolság függvényében választható. SMB TVS közvetlen SMD rézpadra vagy megfelelő hordozóra forrasztható.

## 2. Forrpontok – pontos bekötés

A táblázatban a nyíl a vezetékbe beültetett alkatrészt jelzi. A többi kapcsolat közvetlen. A forrpont-szám mindig a próbanyák oldali számozás; az alkatrészoldalon a funkciófeliratot kell követni. A motor 6 pólusú csatlakozójának sorrendje továbbra sem igazolt.

| Nyák forrpont | Nyák hálózata | Ide forrasztandó vezeték másik vége |
|---|---|---|
| J10.1 | V12_F | J1 DC + → F1 → D1 anód, D1 **katódja** ide |
| J10.2 | GND | J1 DC − |
| J11.1 | V12_F | U1 buck VIN+ |
| J11.2 | GND | U1 buck VIN− |
| J11.3 | GND | U1 buck VOUT− |
| J12.1 | 3V3 | U2 XIAO 3V3 |
| J12.2 | GND | U2 XIAO GND |
| J12.3 | IR_RX_ADC | U2 D0 / GPIO1 |
| J12.4 | ENC_A | U2 D3 / GPIO4 |
| J12.5 | ENC_B | U2 D4 / GPIO5 |
| J12.6 | BUTTON_N | U2 D5 / GPIO6 |
| J13.1 | V12_F | U3 DRV8871 VM/VIN+ |
| J13.2 | GND | U3 DRV8871 GND |
| J13.3 | DRV_IN1 | U3 DRV8871 IN1 |
| J13.4 | DRV_IN2 | U3 DRV8871 IN2 |
| J14.1 | 3V3 | M1 enkóder VCC |
| J14.2 | GND | M1 enkóder GND |
| J14.3 | ENC_A | M1 enkóder A → R6 1 kΩ → ide |
| J14.4 | ENC_B | M1 enkóder B → R7 1 kΩ → ide |
| J15.1 | RX_C | IR_RX fototranzisztor kollektor (C) |
| J15.2 | GND | IR_RX fototranzisztor emitter (E) |
| J16.1 | BUTTON_N | S1 nyomógomb NO egyik lába |
| J16.2 | GND | S1 nyomógomb NO másik lába |
| J17.1 | GND | IR_TX LED katód (K) |
| J17.2 | GND | RGB LED közös katód (K) |
| J18.1 | RX_C | R15 egyik lába (a másik J18.2) |
| J18.2 | IR_RX_ADC | R15 másik lába (1 kΩ, a vezetéken, **nem** közvetlen átkötés) |
| J19.1 | DRV_IN1 | U2 D8 / GPIO7 → R8 1 kΩ → ide |
| J19.2 | DRV_IN2 | U2 D9 / GPIO8 → R9 1 kΩ → ide |

A J10/J11/J13 a teljesítménykábelek csoportja; a J12/J14/J15/J16/J17/J18/J19 jeloldal. Minden csoporton belüli azonos hálózati név a nyákon közösen összekötendő, **de** V12_F, 3V3 és GND egymástól elkülönítve. RX_C és IR_RX_ADC szintén elkülönül, közöttük kizárólag R15 az összekötés. A 3V3-at U2 adja, nem U1.

## 3. Kábelbe szerelt alkatrészek és közvetlen vezetékek

Ezek szándékosan nincsenek a próbanyák kapcsolási rajzán. A táblázat a kötelező bekötésüket rögzíti.

| Alkatrész | Bekötés |
|---|---|
| F1, 5 × 20 mm, 2 A első jelölt | J1 + → lengő biztosítéktartó → D1 anód |
| D1 SB560 | F1 → D1 anód; csíkos katód → J10.1 |
| D3 1N5819 | U1 VOUT+ (mért 5 V) → D3 anód; csíkos katód → U2 5V/VBUS |
| R4, 220 Ω | U2 D1 / GPIO2 → R4 → IR_TX LED anód |
| R6, 1 kΩ | M1 enkóder A → R6 → J14.3 |
| R7, 1 kΩ | M1 enkóder B → R7 → J14.4 |
| R8, 1 kΩ | U2 D8 / GPIO7 → R8 → J19.1 |
| R9, 1 kΩ | U2 D9 / GPIO8 → R9 → J19.2 |
| R15, 1 kΩ | J18.1 → R15 → J18.2, szigetelt lengő összekötés |
| R16, 220 Ω | U2 D6 / GPIO43 → R16 → RGB piros anód |
| R17, 220 Ω | U2 D7 / GPIO44 → R17 → RGB zöld anód |
| R18, 220 Ω | U2 D10 / GPIO9 → R18 → RGB kék anód |
| C5, 100 nF / 50 V | Közvetlenül M1 két motorkapcsa között, nem a GND-re |
| C6, 100 nF / 50 V | Közvetlenül az enkóder VCC és GND között, a szenzor közelében |
| Motor teljesítményvezetékek | U3 OUT1 → M1 első motor kapocs; U3 OUT2 → M1 második motor kapocs |

U1 EN (ha van) és U2 D2/GPIO3 bekötetlen. A nyákon nincs külön 5 V sín: D3 a buck–XIAO közvetlen 5 V-os vezetékében van. A LED-anódok nem mennek a nyákra, hanem a saját soros ellenállásukon át közvetlenül az ESP-re. A motor két teljesítménycsatlakozója egyik oldalon sem GND. Minden lengő alkatrész lábát külön szigeteld, a teljes kötést zsugorcsővel és mechanikus tehermentesítéssel védd.

## 4. Próbanyák kialakítása

- A V12_F és GND motoráramú ágát ne vékony jelvezetősávokkal kösd össze: erős rézsín/0,5 mm² rézvezetékes áthidalás szükséges az E0.2 eredeti tervének megfelelően. A motor visszaárama közvetlenül J13.2-ről a táp csillagpontjára (J10.2) menjen, ne az ESP GND-jén keresztül. A motor és táp teljesítményvezetékek legyenek rövidek és legalább 3 A DC-re alkalmas csatlakozókkal.
- C1/C3/R1 fizikailag a buck VIN/GND közelében, C2/C4/TVS1 és R10/R11 a driver mellett. C7/C8 a XIAO közelében. Ha a közös próbapanel miatt valamelyik kritikus alkatrész túl távol kerülne a moduljától, helyezd közvetlenül a modulnál külön kis panelre; a hálózati bekötés ugyanaz marad. Ellenőrizd a motor PWM alatti tranzienseket, távolságokat, melegedést és a forrpontok rögzítését.
- A biztosítéktartó nem kerül a nyákra, a házhoz sem készül új hely. J1 közelében, a pozitív ágban, zárt 5 × 20 mm-es, a DC zárlati áramhoz megfelelő betéttel és tartóval. A 2 A csak első jelölt; lásd az [eredeti biztonsági/bemérési tervet](electronics.md#4-működés-és-védelem). 
- A 94 × 67 mm PCB-tartó a mechanikai keret, nem kész nyák mérete. A tényleges panelméretet, pozíciókat, kondenzátor lábtávot, furatokat és vezetékezési helyet a megérkezett alkatrészek alapján kell meghatározni.
- A rajz készítésekor KiCad 10.0.8 ERC: 0 hiba, 0 figyelmeztetés, szabványos KiCad könyvtárakkal. A géppel exportált hálózatlista mind a 10 hálózatát és 59 elektromos érintkezőjét ellenőriztük a táblázat és az E0.2 áramkör alapján. Az ellenőrzés ismételhető: `python3 tests/check_probanyak.py` (KiCad CLI és standard KiCad szimbólum-/footprint-könyvtárak szükségesek). Ez nem analóg szimuláció, nem PCB DRC és nem fizikai működési/biztonsági igazolás.
- A korábbi [bekötési és bemérési útmutató](bekotes-kezdoknek.md) változatlanul érvényes. Feszültség alá helyezés előtt az összes pontot folytonosságméréssel ellenőrizd. A prototípust kizárólag áramkorlátozott tápról, felügyelettel próbáld; szereléshez DC és USB kihúzva, motor teljesen megállítva.
