![Zolee Bambu Lab Waste Collector – projektbanner](assets/branding/banner.jpg)

# Zolee Bambu Lab Waste Collector

<p align="center">
  <a href="https://ko-fi.com/E1H8299KGN"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Ko-fi támogatás" height="36"></a>
  <a href="https://revolut.me/zoleebb"><img src="assets/branding/revolut-support.svg" alt="Revolut-me támogatás" height="36"></a>
</p>

A Bambu Lab P1S színes nyomtatásakor keletkező filamenthulladékot automatikusan előre szállító, moduláris, 3D nyomtatható gyűjtő. A meglévő csúszda megmarad, a teljes tartály leemelhető. ESP32, enkóderes DC hajtás, MQTT és kétnyelvű webes vezérlés; önálló működés is.

**P0.3 – 120 mm magas tartály, 1,5 mm-es szilikonlehúzó, ellenőrzött digitális prototípus, fizikai próba még nincs. Ne használd felügyelet nélkül.**
 
![P0 méretezési vázlat](docs/assembly-overview.png)

| Tartalom | Link |
|---|---|
| P1S próbatálca – ezt nyomtasd először | [P0_00_Proba_P1S_PETG.3mf](models/bambu/P0_00_Proba_P1S_PETG.3mf) |
| **Teljes P1S készlet egyetlen 3MF-ben – 18 tálca** | [P0_3_Teljes_gyujto_P1S_PETG.3mf](models/bambu/P0_3_Teljes_gyujto_P1S_PETG.3mf) |
| **Színezett változat – áttetsző PETG fedőkhöz optimalizálva** | [P0_3_Teljes_gyujto_P1S_PETG_atlatszo_fedok.3mf](models/bambu/variants/P0_3_Teljes_gyujto_P1S_PETG_atlatszo_fedok.3mf) |
| Külön részprojektek (opcionális) | [models/bambu/](models/bambu/) |
| Nyomtatási paraméterek és sorrend | [printing.md](docs/printing.md) |
| Régi csúszda ütközésellenőrzése | [chute-fit.md](docs/chute-fit.md) |
| Nyomtatható alkatrészek | [models/](models/) |
| Szerkeszthető, parametrikus CAD | [collector.scad](cad/collector.scad) |
| Mechanika és összeállítás, próbaterv | [mechanical-design.md](docs/mechanical-design.md) |
| Szilikonlehúzó szabási és beépítési vázlat | [wiper-detail.png](docs/wiper-detail.png) |
| Alkatrészlista, magyar források | [BOM.md](docs/BOM.md) |
| Digitális mesh audit | [mesh-audit.json](docs/mesh-audit.json) |
| **Bekötés kezdőknek: minden alkatrész és csatlakozás** | [bekotes-kezdoknek.md](docs/bekotes-kezdoknek.md) |
| Elektronikai terv, kapcsolási rajzok, bekötéslista | [electronics.md](docs/electronics.md) |
| **Próbanyák – szabványos kapcsolási rajz és forrpontlista** | [PDF](electronics/Zolee_WasteCollector_E02_probanyak.pdf) · [KiCad](electronics/Zolee_WasteCollector_E02_probanyak.kicad_sch) · [bekötés](docs/probanyak-E02.md) |
| Firmware 0.1.0, specifikáció | [firmware-spec.md](docs/firmware-spec.md) |
| Firmware forrás, fordítás és MQTT | [firmware/README.md](firmware/README.md) |
| Automatikus firmware-kiadás és USB/OTA | [releases.md](docs/releases.md) · [GitHub Releases](https://github.com/ZoleeBB/ZoleeBambuLabWasteCollector/releases) |
| Folytatási pont | [development-status.md](docs/development-status.md) |

A névleges 429 × 220 × 120 mm teljes befoglaló méretű készülék eleje a nyomtató elejéhez igazodik; a velünk egyeztetett régi 300 × 65 mm-es kosár méretei alapján készült önálló adapter csatlakozik hozzá. A széles héj 358 mm hosszú (a mért 360 mm határ előtt 2 mm szerelési hézaggal), a meglévő oldalfalak között csak a keskeny adapter nyúlik hátra. A P0.3 változat 62 lánctagot használ; a korábbi P0–P0.2 fájlokat ne nyomtasd. A meglévő csúszda/kosár modellje és a felhasználó fotói nem részei a repónak. Az első nyomtatás előtt olvasd el a próbamenetet. A 8–10 órás felügyelet nélküli működés cél, nem igazolt teljesítmény.
