# Fejlesztési státusz – P0.3
2027-01-01

- [x] Meglévő kosár méretkiértékelése, eredeti csúszda újranyomtatása nélkül.
- [x] Parametrikus mechanikai CAD, két részes héj, láncos futószalag, hajtás, elülső lehúzó, oldalvezetés, szervizburkolatok.
- [x] 30 STL export és hálóellenőrzés; négy, P1S PETG beállításokat tartalmazó Bambu Studio 3MF projekt.
- [x] Csúszda meglévő oldalfalainak figyelembevétele, a teljes CAD rövidítése és a fogadórész módosítása; a meglévő csúszda referencia mesh-ével digitális illesztés-ellenőrzés.
- [x] A 360 mm közvetlenül mért oldalfalpozíció alapján 358 mm-es héj és korrigált adapter; újragenerált 3MF projektek.
- [x] Teljes P0.3 nyomtatási készlet egyetlen, 18 tálcás Bambu Studio 3MF projektben, 163 példány; tárgyszintű paraméterek és darabszám ellenőrzése.
- [x] 120 mm-es ház, áthelyezett elektronikafedél és fogózsebek; 1,5 mm-es szilikonlehúzó, szabási vázlat.
- [x] Alkatrészlista és próba/összeszerelési útmutató.
- [ ] Fizikai próba: csúszda illesztőnyelv és rámpa, csap/dugó/3 lánctag, csapágy, motortartó.
- [ ] Próbák alapján CAD revízió; csak utána a teljes méretű nyomtatás és összeszerelés.
- [x] [Részletes kezdő bekötési útmutató](bekotes-kezdoknek.md), a változatlan E0.2 kapcsoláshoz.
- [x] E0.2 egyszerűsített, relé és mikrokapcsolók nélküli elektronikai BOM-ellenőrzés, bekötéslista, három rajz és ESP32 lábkiosztás.
- [x] F1 a saját 5 × 20 mm-es, zárt lengő biztosítéktartóhoz dokumentálva; P0.3 geometria változatlan. A tényleges tartó beépíthetősége, DC-minősítése és a biztosíték értéke bemérendő.
- [x] [E0.2 próbanyák: szerkeszthető KiCad és PDF rajz, 29 forrpont, külön kábelköteg](probanyak-E02.md); KiCad ERC 0 hiba / 0 figyelmeztetés, exportált hálózatlista 59 érintkezője ellenőrizve. Nincs kész PCB-layout vagy igazolt fizikai működés.
- [ ] Motor- és optikai mérés, áramkorlát, tápvédelem, rögzítés, fix védőburkolatok fizikai hozzáférés-ellenőrzése (nincs fedélretesz).
- [x] Firmware 0.1.0 forrás: önálló/közvetlen/bridge MQTT, kétnyelvű web UI, optika, enkóder, NVS és opcionális pause/resume; 16 host állapotgép-teszt.
- [x] ESP32-S3 fordítás és böngészős UI teszt GitHub Actions-ben; a végső firmware-hez az Actions build artifactját kell használni.
- [x] Jóváhagyott projektbanner a README elején, projektlogó a kétnyelvű, minden webnézet fölött megjelenő támogatási blokkban.
- [x] Automatikus kiadási workflow és dokumentáció ([kiadások](releases.md)); PR-merge után indulhat a publikálás, valós release még nincs.
- [ ] Fizikai firmware üzembehelyezés, valós MQTT pause/resume és végleges BOM.
- [ ] Üres és terhelt, felügyelt hosszú futásteszt, elakadási tesztek.

A P0.3 tartály 120 mm magas, a meglévő 1,5 mm-es szilikonhoz új lejtős híd és szorító készült; az összes 3MF és érintett STL újragenerálva. A fogadórész és a hajtás mérete változatlan. A P0 digitális prototípus. Nem minősített, a valós működés és a 8–10 órás megbízhatóság még nem igazolt. Az első lépés a próbatálca, nem a teljes nyomtatás. A következő fejlesztési pontot ez a dokumentum rögzíti.
