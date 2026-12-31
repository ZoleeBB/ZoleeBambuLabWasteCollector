# Fejlesztési státusz – P0.2
2026-12-31

- [x] Meglévő kosár méretkiértékelése, eredeti csúszda újranyomtatása nélkül.
- [x] Parametrikus mechanikai CAD, két részes héj, láncos futószalag, hajtás, elülső lehúzó, oldalvezetés, szervizburkolatok.
- [x] 30 STL export és hálóellenőrzés; négy, P1S PETG beállításokat tartalmazó Bambu Studio 3MF projekt.
- [x] Csúszda meglévő oldalfalainak figyelembevétele, a teljes CAD rövidítése és a fogadórész módosítása; a meglévő csúszda referencia mesh-ével digitális illesztés-ellenőrzés.
- [x] A 360 mm közvetlenül mért oldalfalpozíció alapján 358 mm-es héj és korrigált adapter; újragenerált 3MF projektek.
- [x] Teljes P0.2 nyomtatási készlet egyetlen, 18 tálcás Bambu Studio 3MF projektben, 163 példány; tárgyszintű paraméterek és darabszám ellenőrzése.
- [x] Alkatrészlista és próba/összeszerelési útmutató.
- [ ] Fizikai próba: csúszda illesztőnyelv és rámpa, csap/dugó/3 lánctag, csapágy, motortartó.
- [ ] Próbák alapján CAD revízió; csak utána a teljes méretű nyomtatás és összeszerelés.
- [x] E0.2 egyszerűsített, relé és mikrokapcsolók nélküli elektronikai BOM-ellenőrzés, bekötéslista, három rajz és ESP32 lábkiosztás.
- [ ] Motor- és optikai mérés, áramkorlát, tápvédelem, rögzítés, fix védőburkolatok fizikai hozzáférés-ellenőrzése (nincs fedélretesz).
- [ ] Firmware (MQTT + HTTP, Loxone-közvetlen kapcsolat nélkül), teszt és végleges BOM.
- [ ] Üres és terhelt, felügyelt hosszú futásteszt, elakadási tesztek.

A mechanika jelenleg 150 mm magas; 120 mm javasolt alternatíva, felhasználói döntésig a CAD és 3MF változatlan. A P0 digitális prototípus. Nem minősített, a valós működés és a 8–10 órás megbízhatóság még nem igazolt. Az első lépés a próbatálca, nem a teljes nyomtatás. A következő fejlesztési pontot ez a dokumentum rögzíti.
