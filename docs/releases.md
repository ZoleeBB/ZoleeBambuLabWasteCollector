# Automatikus firmware-kiadás

A [GitHub Actions workflow](../.github/workflows/firmware.yml) a Zolee Energy Flow Display kiadási mintájához igazodik: a mainre **igazoltan összevont PR** után, csak sikeres ellenőrzés és fordítás esetén készül GitHub Release. Sem PR-nyitás, sem fejlesztői feltöltés, sem összevonás nélkül lezárt PR nem publikál. A közvetlen main push és a kézi workflow-indítás csak tesztcsomagot készít.

## Működés

1. A PR ellenőrzése: valódi Chromium webteszt, E0.2 statikus ellenőrzés, partíció- és natív C++ tesztek, JavaScript szintaxis, release verzióválasztó teszt.
2. A main merge után újra lefut minden ellenőrzés az összevont commiton. A GitHub API ellenőrzi a PR merge SHA-ját, a célágat és a célrepót.
3. Első kiadás: **v0.1.0**. Utána a legnagyobb stabil tag patch-verziója nő (pl. v0.1.0 → v0.1.1; v0.1.9 → v0.2.0). A fejlesztői és CI build verziója külön jelzett.
4. A kiadási verzió a binárisban is szerepel. A PlatformIO 6.1.18 / espressif32 6.10.0 az egyetlen fordítási út. A csomagoló ellenőrzi a beágyazott verziót és az USB-csomag tartalmát.
5. A publikáló job egyedül kap írási jogot. A tag a tesztelt main commitra mutat, a fájlokat először draft release-be tölti, csak utána publikálja. A workflow nem ír felül meglévő release-fájlt, nem töröl korábbi verziót és nem hoz létre közvetlen main pushból kiadást.

## Letölthető mellékletek

A [Releases](https://github.com/ZoleeBB/ZoleeBambuLabWasteCollector/releases) oldalon az első összevonás és sikeres kiadás **után** jelennek meg:

| Fájl | Mire való? |
|---|---|
| `ZoleeBambuLabWasteCollector-vX.Y.Z-ota.bin` | Csak a firmware. Helyi webfelület → Rendszer → Firmware-frissítés. |
| `ZoleeBambuLabWasteCollector-vX.Y.Z-factory.bin` | Teljes összevont USB telepítő kép, a 0x0 címre. Csak első telepítésre/helyreállításhoz. |
| `ZoleeBambuLabWasteCollector-vX.Y.Z-usb.zip` | A factory és külön flash-fájlok, magyar telepítési útmutató, bekötési rajzok. |
| `build-info.json` | Pontos tag, commit, hardver, build és fájlok ellenőrzőösszegei. |
| `SHA256SUMS.txt` | Az összes kiadási fájl ellenőrzőösszege. |

A tesztelt Actions artifact 7 napig marad meg; az azonos futásból készült GitHub Release mellékletei nem járnak le ettől. A kiadás nem indít automatikus OTA-t a készüléken, az új binárist egyelőre kézzel kell feltölteni.

## USB telepítés és OTA

A DC adaptert válaszd le az USB-telepítés előtt. A ZIP `TELEPITES.txt` fájlja tartalmazza a parancsot; első telepítésnél a megadott flash-terület és a korábbi beállítások felülíródhatnak. OTA-nál a motor mentetten letiltott állapotban legyen, DC kihúzva, és kizárólag az **-ota.bin** fájlt használd. Nincs aláírt OTA, ezért csak saját ellenőrzött csomagot tölts fel.

## Hibakezelés

Sikertelen ellenőrzés vagy fordítás után nincs tag és release. Ha a feltöltés félbeszakad, a tag/draft megmarad; **Re-run failed jobs** újra felhasználhatja a sikeresen előállított artifactot. Meglévő fájl bájtra eltérő tartalma esetén hibával leáll, nem írja felül. A publikálás ismét a GitHub API-val ellenőrzi a PR-t és a commitot. Már publikált kiadás mellékleteit nem egészíti ki és nem cseréli. Az első valódi publikálási út a main merge után próbálható; fejlesztés közben nincs kiadás.

A kiadott firmware továbbra is fejlesztői prototípus, nem igazolt hardveres működés. Lásd [firmware dokumentáció](firmware-spec.md) és [elektronika](electronics.md).
