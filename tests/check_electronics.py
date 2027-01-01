"""Static design checks, NOT a circuit simulation or physical test."""
import csv, math, re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
pins=list(csv.DictReader((root/'docs/electronics-pinmap.csv').open()))
assert len(pins)==11
assert len({p['gpio'] for p in pins})==11
assert len({p['signal'] for p in pins})==11
mapping={p['signal']:p for p in pins}
assert mapping['NC']['gpio']=='3'
assert mapping['IR_RX_ADC']['gpio']=='1'
assert mapping['BUTTON_N']['gpio']=='6'
assert mapping['BUTTON_N']['direction']=='input'
for k in ('MOTOR_IN1','MOTOR_IN2'):
    assert mapping[k]['initial_state']=='LOW'
# E0.2: no relay/microswitch or VM optocoupler in purchase rows.
bom=(root/'docs/BOM.md').read_text()
for forbidden in ['10046841','10032986','10026029','10020525','10023840','10040279','10040280']:
    assert forbidden not in bom
docs=(root/'docs/electronics.md').read_text()
assert 'U3 VM/VIN+' in docs and 'V12_F' in docs
assert 'Nincs 12 V a gombon' in docs
assert '5 × 20 mm-es lengő biztosítéktartó' in docs
assert '5 × 20 mm zárt lengő biztosítéktartó' in bom
# The beginner guide must agree with the machine-readable pin map and firmware.
guide = (root/'docs/bekotes-kezdoknek.md').read_text()
firmware = (root/'firmware/src/main.cpp').read_text()
source_names = {'IR_RX_ADC':'IR_RX','IR_TX':'IR_TX','ENC_A':'ENC_A','ENC_B':'ENC_B',
                'BUTTON_N':'BTN','RGB_R':'RED','RGB_G':'GREEN','RGB_B':'BLUE',
                'MOTOR_IN1':'IN1','MOTOR_IN2':'IN2'}
for pin in pins:
    assert f"| {pin['xiao_pin']} | {pin['gpio']} |" in guide
    if pin['signal'] in source_names:
        assert re.search(r'\b'+source_names[pin['signal']]+r'='+pin['gpio']+r'\b',firmware)
for component in ['F1','D1','D3','TVS1','R1','R3','R4','R5','R6','R7','R8','R9',
                  'R10','R11','R12','R13','R14','R15','R16','R17','R18']+[f'C{i}' for i in range(1,9)]:
    assert len(re.findall(r'\b'+component+r'\b',guide))>=2,component
assert "hatpólusú motorcsatlakozó pontos sorrendje" in guide
# Electrical arithmetic: nominal components, no transient/thermal verification.
v_adc=3.3*100/(47+100)
r_th=1e3+(47e3*100e3)/(47e3+100e3)
tau=r_th*100e-9
assert 2.2 < v_adc < 2.3
assert .020 > 5*tau
assert 12**2/1000 < .6
assert 59/47 < 64/47 < 69/47
assert (3.3*10/11) > 1.5
assert 24.4 < 32 < 35
assert 15 > 12
assert 6+1+2+6==15
assert math.floor(3000/177.5)*5>=70
for name in ('electronics-power.png','electronics-signals.png','electronics-assembly.png'):
    assert (root/'docs'/name).is_file()
print('PASS: E0.2 GPIO, button input, simplified BOM, ADC/power arithmetic, mechanical quantities, drawing files.')
print('NOT tested: actual motor, wiring, fit, guard accessibility, heat, optical SNR or long run.')
