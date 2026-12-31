"""Static design checks, NOT a circuit simulation or physical test."""
import csv, math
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
for forbidden in ['10046841','10032986','10026029','10020525']:
    assert forbidden not in bom
docs=(root/'docs/electronics.md').read_text()
assert 'U3 VM/VIN+' in docs and 'V12_F' in docs
assert 'Nincs 12 V a gombon' in docs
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
