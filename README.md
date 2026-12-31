# Zolee Bambu Lab Waste Collector

A Bambu Lab P1S színes nyomtatásakor keletkező filamenthulladékot automatikusan előre szállító, moduláris, 3D nyomtatható gyűjtő. A meglévő csúszda megmarad, a teljes tartály leemelhető. ESP32, enkóderes DC hajtás, MQTT és HTTP API a tervezett vezérléshez.

**P0 – ellenőrzött digitális prototípus, fizikai próba még nincs. Ne használd felügyelet nélkül.**
 
![P0 méretezési vázlat](docs/assembly-overview.png)

| Tartalom | Link |
|---|---|
| P1S próbatálca – ezt nyomtasd először | [P0_fit_test_P1S.3mf](models/P0_fit_test_P1S.3mf) |
| Nyomtatható alkatrészek | [models/](models/) |
| Szerkeszthető, parametrikus CAD | [collector.scad](cad/collector.scad) |
| Mechanika és összeállítás, próbaterv | [mechanical-design.md](docs/mechanical-design.md) |
| Alkatrészlista, magyar források | [BOM.md](docs/BOM.md) |
| Digitális mesh audit | [mesh-audit.json](docs/mesh-audit.json) |
| Firmware követelmények | [firmware-spec.md](docs/firmware-spec.md) |
| Folytatási pont | [development-status.md](docs/development-status.md) |

A névleges 430 × 220 × 150 mm-es tartály eleje a nyomtató elejéhez igazodik; a velünk egyeztetett régi 300 × 65 mm-es kosár méretei alapján készült önálló adapter csatlakozik hozzá. A meglévő csúszda/kosár modellje és a felhasználó fotói nem részei a repónak. Az első nyomtatás előtt olvasd el a próbamenetet. A 8–10 órás felügyelet nélküli működés cél, nem igazolt teljesítmény.
