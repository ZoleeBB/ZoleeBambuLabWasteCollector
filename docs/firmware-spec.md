# Firmware – tervezett követelmények (P2, még nincs firmware)

Hardver: Seeed XIAO ESP32-S3, 12 V DC adapter, GA25-370 35 rpm enkóderes hajtómotor, DRV8871 motorvezérlő, 5 V buck táp. Az enkódert 3,3 V kompatibilis jelszinttel kell használni; impulzus/számlálás és szabad pin-kiosztás bemérése szükséges. A helyi LED, nyomógomb és optikai kapu akkor is működjön, ha nincs Wi-Fi. Újraindításkor a motor leállított állapotban marad. A firmware nem helyettesíti a mechanikai burkolatot, a tápbiztosítékot vagy a fizikai biztonsági reteszt.

## Üzemmód
- Nyomtatás közben a tényleges filamentváltások számolása, nem a beszerelt AMS tekercsek számából való becslés. Az MQTT raw `print.ams.tray_now`, `tray_tar`, `tray_pre`, `ams_status` és `print.gcode_state` mezők pontos értelmezését a valódi üzenetekkel kell validálni; a 255 üres/nem aktív állapot nem filamentváltás. Az aktuális feladatban ténylegesen használt különböző tálcák száma csak megbízható feladatadatból ismert, egyébként futás közben megfigyelt érték.
- Kezdő, állítható beállítás: 5 érvényes színváltás vagy 10 perc aktív nyomtatás után rövid előretovábbítás, a táv/impulzusszám a P1 próbán pontosítandó. Az optikai kapu mérése ettől független; időben tartós takarás esetén kísérlet a torlódás megszüntetésére, majd korlátozott számú próbálkozás után leállítás és hiba.
- Enkóder mozgásellenőrzés, futásidő-korlát, elakadás és kapcsolatvesztés felügyelet; nincs végtelen motorpróba. Kézi léptetés csak biztonságos fedélállapotban. Hiba kézzel nyugtázható, a nyomtatót automatikusan nem indítjuk újra.
- A nyomtató szüneteltetése csak opcionális, kifejezetten engedélyezett és az MQTT parancsút valós tesztjével igazolt funkció. A jelenlegi brokeres integráció nem feltétlenül teszi lehetővé a parancs visszairányát.
- Optika: zárt csatornában kis nyílású 940 nm-es fénysugár, megfelelő szűrős vevő. Felváltva adó BE/KI mintavételezés és differencia, sötét és világos kalibráció, beragadt/elvágott vezeték hiba. Nem garantált, hogy az összes hulladékfajta megakasztja a fényt; tényleges próba kell. Ha elégtelen, a cserélhető rámpa szenzorfészkét módosítjuk biztonságosabb koncentrált optikára.

## Integráció
- Meglévő MQTT broker: konfigurálható printer-topic (raw JSON vagy normalizált mezők), önálló eszköztopicképek állapot/hiba/motor/parancs; például `zolee/wastecollector/state` és `zolee/wastecollector/command`.
- Helyi HTTP API: állapot lekérdezése és ellenőrzött kézi parancsok, beállítások, biztonságos azonosítás a helyi hálózaton. MQTT és HTTP azonos, közös állapotgépet kezel.
- Nincs közvetlen Loxone-felhasználói hitelesítés vagy folyamatos Loxone-bejelentkezés; Loxone az MQTT brokeren vagy a készülék helyi HTTP API-ján keresztül kapcsolódik.
- A végleges pin-kiosztás, tápvédelem, API és konfiguráció dokumentálása P2 feladat. Sem jelszó, sem privát MQTT broker adat, sem nyomtató LAN hozzáférési kód nem kerül a nyilvános repóba.
