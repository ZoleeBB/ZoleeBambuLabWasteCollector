# Mechanikai tervezés – P0 prototípus

## Követelmények és koordináták
- P1S, két AMS. Régi mágneses csúszda marad, kábel nem megy a csúszdára.
- Névleges külső befoglaló méret: 430 × 220 × 150 mm. x=0 a nyomtató eleje, x=430 hátul; y=0 a nyomtató felőli oldal; asztal z=0. A 65 mm széles csatlakozás a hátsó belső sarokban, y=0…65.
- A felhasználó 3MF-jének kivehető kosara 300×65×50 mm; az új kosár eleje 130 mm-rel előrébb kerül. A régi kosár szimmetriatengelyi metszetében a hátsó felület kb. 42–43 mm magasan, az illesztőnyelv középpontja az új x≈409,7; y=32,5. Az alsó nyelv kb. 12×37 mm kapszula alakú, felfelé szélesedik. Új, önállóan modellezett illesztőelem készül méretek alapján, a régi mesh nem kerül a nyilvános repóba. A tényleges nyílásba illeszkedést próbadarabbal kell igazolni.
- A 430 mm teljes hossz két részből épül (névleges héjbontás x=205). A hátsó nyúlvány külön cserélhető. A tényleges nyomtatótér és brim miatt minden alkatrész ≤245 mm, 0,4 mm fúvóka ajánlott.
- A szalag 182 mm széles; 72 db 10 mm osztású PETG lánctag, Ø3 mm fémcsapok. A felső ág a teljes gyűjtőtéren előre halad. Két 6 fogú azonos osztókerekes tengely, 330 mm tengelytáv, tengelyközép z=17,5; 8 mm fém tengelyek, 608 csapágyak, három szinkron lánckerék/tengely. A hajtás 1:1: két azonos evolvens fogaskerék, az enkóderes motor a tálca eleje alatt keresztben rejtve. A motor áram- és nyomatékhatárát mérni kell.
- A felső ágat cserélhető támasztófedél tartja; a két szalagág térben külön van. Az alsó ágat a sima alj és oldalburkolat védi. A felső ág elején állítható és tisztítható lehúzóél, a két oldalon túlnyúló védőperem. A szalag nem kap kiálló bordát: a hézagos, vékony hulladékszálak ne akadjanak a lehúzóélbe. A vékony részecskékkel szembeni tömítettséget ténylegesen próbálni kell.
- A hátsó tengely két oldala külön ±3 mm állítható, azonos értékre kell igazítani. A szalag elején árnyékolt, külön fedett hajtómű, a szervizoldal hozzáférhető. A hátsó csatlakozó teljesen a tartályhoz tartozik, az asztalról kiemelhető.
- A fogadórámpa a szükséges alacsony szalagsík és a meglévő illesztőnyelv miatt viszonylag enyhe: a tényleges hulladékkal az első prototípus tesztjének legfontosabb pontja. A szenzort a fix rámpán méretezzük, a beltér alsó síkja felett kb. 1,7 mm-rel. A fénykapu csak itt látja a torlódást, nem a teljes csúszdát.
- Kivehető elektronikai fedél a külső oldalon, USB-C hozzáférés, elöl gomb és RGB LED, DC aljzat a hátsó részen. A pontos PCB-rögzítés a tényleges alkatrészek és csatlakozók bemérése után véglegesíthető.

## Fejlesztési státusz
1. P0: geometriai CAD és méretpróbák, a lánctag/illesztőnyelv tesztelése. Nem használható felügyelet nélkül.
2. P1: használható szerkezet, csapágyak, szalag, lehúzó, érintésvédő burkolatok; üres és valós hulladékkal folyamatos teszt.
3. P2: táp- és vezérlőelektronika, firmware, hibabiztos üzem, MQTT + HTTP API. Terhelési, elakadás-, újraindítás- és hosszú futásteszt.
