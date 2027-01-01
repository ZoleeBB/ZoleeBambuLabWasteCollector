"""E0.2 board-only connectivity audit (KiCad 10 CLI). Not analog simulation or PCB DRC."""
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
sch = root / 'electronics/Zolee_WasteCollector_E02_probanyak.kicad_sch'
# Independently specified from E0.2 electronics.md and probanyak-E02.md.
# Pin 1 of TVS1 is cathode; C1/C2 pin 1 is positive.
expected = {
    'V12_F': 'J10.1 J11.1 J13.1 R1.1 C1.1 C2.1 C3.1 C4.1 TVS1.1',
    'GND': 'J10.2 J11.2 J11.3 J12.2 J13.2 J14.2 J15.2 J16.2 J17.1 J17.2 '
           'R1.2 R10.2 R11.2 R14.2 C1.2 C2.2 C3.2 C4.2 C7.2 C8.2 TVS1.2',
    '3V3': 'J12.1 J14.1 R3.1 R5.1 R12.1 R13.1 C8.1',
    'BUTTON_N': 'J12.6 J16.1 R3.2',
    'DRV_IN1': 'J13.3 J19.1 R10.1',
    'DRV_IN2': 'J13.4 J19.2 R11.1',
    'ENC_A': 'J12.4 J14.3 R12.2',
    'ENC_B': 'J12.5 J14.4 R13.2',
    'RX_C': 'J15.1 J18.1 R5.2 R14.1',
    'IR_RX_ADC': 'J12.3 J18.2 C7.1',
}
expected = {k: set(v.split()) for k, v in expected.items()}
assert sum(map(len, expected.values())) == 59
with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    subprocess.run(['kicad-cli', 'sch', 'erc', '--exit-code-violations',
                    '-o', str(d/'erc.txt'), str(sch)], check=True)
    subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '--format', 'kicadxml',
                    '-o', str(d/'net.xml'), str(sch)], check=True)
    tree = ET.parse(d/'net.xml')
    actual = {n.attrib['name'].lstrip('/'):
              {x.attrib['ref'] + '.' + x.attrib['pin'] for x in n}
              for n in tree.findall('./nets/net')}
    assert actual == expected, {k: (expected.get(k), actual.get(k))
                                for k in expected.keys() | actual.keys()
                                if expected.get(k) != actual.get(k)}
    components = {n.attrib['ref']: n for n in tree.findall('./components/comp')}
    assert len(components) == 25
    assert {r for r in components if r.startswith('J')} == {f'J{i}' for i in range(10,20)}
    assert not set('F1 D1 D3 R4 R6 R7 R8 R9 R15 R16 R17 R18 C5 C6'.split()) & components.keys()
    values = {r: n.findtext('value') for r, n in components.items()}
    for r in ['R3', 'R10', 'R11', 'R12', 'R13']:
        assert values[r] == '10k'
    for r, v in {'R1':'1k / 0.6W','R5':'47k','R14':'100k','TVS1':'P6SMBJ15A',
                 'C1':'470µ / 35V','C2':'470µ / 35V','C3':'100n / 50V',
                 'C4':'100n / 50V','C7':'100n / 50V','C8':'100n / 50V'}.items():
        assert values[r] == v
    tvs = components['TVS1']
    assert tvs.find('libsource').get('part') == 'D_Zener'
    assert components['C1'].find('libsource').get('part') == 'C_Polarized'
    assert components['C2'].find('libsource').get('part') == 'C_Polarized'
    assert components['C8'].find("property[@name='dnp']") is not None
    # Ensure documented 29 pad rows reflect the exported nets.
    doc = (root/'docs/probanyak-E02.md').read_text()
    for net, members in actual.items():
        for pin in members:
            if pin.startswith('J'):
                assert f'| {pin} | {net} |' in doc, (pin,net)
print('PASS: KiCad ERC; 10 nets, 59 pins, 29 cable pads, 15 passive positions, exact values and polarity symbols.')
print('NOT tested: hardware, footprints against physical parts, signal integrity, PCB DRC, current, heat.')
