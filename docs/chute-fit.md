# P0.2 – a meglévő csúszda oldalfalainak figyelembevétele

A felhasználó helyesen jelezte a P0 modell rajzán, hogy a gyári/korábbi csúszdának két, a tartályt körülölelő **oldalfala** van. Az eredeti csatolt 3MF a leválasztott kosár és a csúszda geometriáját is tartalmazta. Az eredeti mesh nem kerül a repóba; kizárólag helyi geometriai viszonyításra és vizsgálatra használtuk.

## Mért koordináták és a módosítás

Az eredeti kosár 300 × 65 × 50 mm, a helyi koordináta-rendszerben az illesztőnyelv középpontja x=279,5, y=32,5. A nyomtató elejéig hiányzó 130 mm miatt a cél x=409,5, y=32,5. A helyi referenciaként használt csúszda mesh 226,8 × 71 × 197 mm; a csúszda eredeti koordinátáiban a fogadó aljzat középpontja (-78,4;12,5). A csúszdát 90°-kal a megfelelő irányba forgatva, a két aljzat középpontját és az asztalsíkot egymáshoz igazítva a fogadó oldalfalak első pontja x=361,5 mm. A korábbi P0 széles tartálya x=410-ig ért, ezért az elméleti összeállítás valóban ütközött (kb. 22,79 cm³ digitális metszettérfogat).

**Pontosítás (felhasználói közvetlen mérés):** a meglévő csúszda oldalfalának vége a nyomtató elejétől 360 mm-re van. Ez felülírja az előző, 130 mm-es méretből becsült 361,5 mm-es pozíciót. A P0.2 a referenciát 1,5 mm-rel előrébb igazítja; a fogadó aljzat új középpontja x=408 mm, y=32,5 mm. 

A P0.2-ben:
- A széles tartály hátsó külső fala x=358, tehát a 360 mm-nél kezdődő régi csúszda előtt 2 mm névleges távolság marad. A nyomtató elejéhez igazított x=0 változatlan.
- A hátsó tengely x=332, az eleje x=52; 280 mm tengelytáv és **62 db 10 mm osztású lánctag**. Nincs széles forgó alkatrész a régi fogadó falain belül.
- Csak az önálló, fokozatosan keskenyedő és a régi lekerekített sarkok felé visszahúzott, saját geometriájú rámpa nyúlik x≈427-ig. Az alulra nyúló illesztőcsap helye x=408, y=32,5.
- A rámpa névleges z=32,4…60 mm, kb. 16° lejtéssel; a fénykapu x=350-nél, tehát a meglévő oldalfalak előtt van, nem fúrunk bele a régi csúszdába.
- A széles tároló rész rövidebb, de a teljes készülék elülső-hátsó helyigénye és szélessége lényegében változatlan. A tárolási időt továbbra is valós hulladékkal kell igazolni.

## Ellenőrzés

A [check_chute_fit.py](../tests/check_chute_fit.py) az eredeti felhasználói 3MF-ből ideiglenesen létrehozza az igazított csúszda geometriáját, majd OpenSCAD Boolean metszéssel vizsgálja a névleges illesztést, a függőleges emelés mintapontjait, és 40 mm megemelés után a 20, 50 és 100 mm előrefelé kihúzást. A vizsgálat nem helyettesíti a valós nyomtatási tűrések, rugalmasság, kábelvezetés, illesztő mozgás és hulladékáramlás próbáját.

Elsőként a [P0_00_Proba_P1S_PETG.3mf](../models/bambu/P0_00_Proba_P1S_PETG.3mf) 2. tálcáján szereplő csatlakozót próbáld; **az előző P0.1 csatlakozó, hátsó héj, hátsó tető, hátsó védőgát és hátsó szervizfedél, valamint a P0 72 tagú szalagja elavult**. Ne módosítsd a meglévő csúszdát, a javított adapternek kell hozzá igazodnia.

A végső vizsgálat géppel ellenőrizhető eredménye: [chute-fit-audit.json](chute-fit-audit.json).

## P0.3 – újraellenőrzés a 120 mm-es házzal

A fogadórész STL-je bitazonos a P0.2-vel; a 358 mm-es héjhossz, a 360 mm-es régi oldalfalpozíció, a 2 mm-es névleges illesztési távolság és a szalag geometriája változatlan. Az új alacsonyabb házzal és tetővel a kilenc fenti névleges metszetvizsgálat ismét sikeres. A fizikai illeszkedés és a szabad kihúzás még próbadarabbal ellenőrzendő.
