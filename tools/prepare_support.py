#!/usr/bin/env python3
"""Port the shared Energy Flow Display support card into the single-page web UI."""
import base64
import html
import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = {
    "revolut_me_url": ("revolut.me", "Revolut.me", "supportRev"),
    "ko_fi_url": ("ko-fi.com", "Ko-fi", "supportKo"),
}
START = "<!--SUPPORT:START-->"
END = "<!--SUPPORT:END-->"

def render():
    links = json.loads((ROOT / "assets/support-links.json").read_text())
    assert set(links) == set(LABELS)
    image = (ROOT / "assets/branding/logo-web.png").read_bytes()
    assert image[:16] == b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
    width, height = struct.unpack(">II", image[16:24])
    assert len(image) <= 8192 and 0 < width <= 240 and 0 < height <= 128
    uri = "data:image/png;base64," + base64.b64encode(image).decode()
    logo = (f'<div class="support-brand"><img class="support-logo" src="{uri}" '
            f'width="{width}" height="{height}" alt="Zolee Bambu Lab Waste Collector" decoding="async"></div>')
    buttons = []
    for key, (host, name, label) in LABELS.items():
        url = links[key]
        if not re.fullmatch(r"https://" + re.escape(host) + r"/[A-Za-z0-9._-]+", url):
            raise ValueError(f"Invalid support URL: {key}")
        text = f"Támogatás: {name}"
        buttons.append(f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener noreferrer" '
                       f'referrerpolicy="no-referrer" data-t="{label}" data-t-aria="{label}Aria" '
                       f'aria-label="{text} – új lapon nyílik meg">{text}</a>')
    template = (ROOT / "assets/web/support.html").read_text()
    card = (template.replace("{{LOGO}}", logo)
            .replace("{{TITLE}}", "A fejlesztés támogatása")
            .replace("{{COPY}}", "Ha hasznosnak találod a programot, önkéntes támogatással segítheted a fejlesztését. A program minden funkciója és minden kiadott frissítése támogatás nélkül is ingyenesen elérhető. A támogatásért nem jár külön szolgáltatás vagy jogosultság.")
            .replace("{{LINKS}}", "".join(buttons))
            .replace('id="development-support-title"', 'id="development-support-title" data-t="supportTitle"')
            .replace('<p>', '<p data-t="supportCopy">', 1))
    return START + '\n' + '<div class="support-wrap">' + card + '</div>\n' + END

def main():
    p = ROOT / "firmware/include/ui.hpp"
    source = p.read_text()
    assert source.count(START) == source.count(END) == 1
    generated = source.split(START, 1)[0] + render() + source.split(END, 1)[1]
    if "--check" in sys.argv:
        assert source == generated, "Run python tools/prepare_support.py"
    else:
        p.write_text(generated)

if __name__ == "__main__":
    main()
