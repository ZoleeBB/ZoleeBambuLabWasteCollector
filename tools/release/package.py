#!/usr/bin/env python3
"""Package the verified ESP32-S3 application and complete USB installation."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import zipfile

tag = os.environ["RELEASE_TAG"]
sha = os.environ["GITHUB_SHA"]
prefix = "ZoleeBambuLabWasteCollector-" + tag
source = Path("firmware/.pio/build/xiao_esp32s3")
dist = Path("dist")
dist.mkdir(exist_ok=True)
app = dist / (prefix + "-ota.bin")
factory = dist / (prefix + "-factory.bin")
shutil.copyfile(source / "firmware.bin", app)
shutil.copyfile(source / "factory.bin", factory)
assert tag[1:].encode() + b"\0" in app.read_bytes(), "Version missing in firmware!"
with zipfile.ZipFile(dist / (prefix + "-usb.zip"), "w", zipfile.ZIP_DEFLATED) as z:
    z.write(factory, "factory.bin")
    for f in ("bootloader.bin", "boot_app0.bin", "partitions.bin", "firmware.bin"):
        z.write(source / f, f)
    for f in ("README.md", "docs/bekotes-kezdoknek.md", "docs/electronics.md",
              "docs/electronics-power.png", "docs/electronics-signals.png",
              "docs/electronics-assembly.png", "firmware/README.md"):
        z.write(f, f)
    z.writestr("TELEPITES.txt",
               "XIAO ESP32-S3 – 12 V DC kihúzva, USB csatlakoztatva.\n"
               "Telepítés (a flash írt tartománya felülíródik):\n"
               "python -m pip install esptool==4.8.1\n"
               "python -m esptool --chip esp32s3 --port COM5 write_flash 0x0 factory.bin\n"
               "COM5 helyére a tényleges portot írd. OTA-hoz NEM a factory.bin kell.\n")
    for name in ("factory.bin", "firmware.bin"):
        assert z.read(name) == (source / name).read_bytes()
assets = sorted(dist.iterdir())
info = {"tag": tag, "commit": sha, "board": "seeed_xiao_esp32s3",
        "platformio": "6.1.18", "platform": "espressif32@6.10.0",
        "files": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in assets}}
(dist / "build-info.json").write_text(json.dumps(info, indent=2) + "\n")
(dist / "SHA256SUMS.txt").write_text("".join(
    f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n"
    for p in sorted(dist.iterdir())))
