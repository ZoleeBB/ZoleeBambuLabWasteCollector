"""Static design checks, NOT a circuit simulation or physical test."""
import csv, itertools, math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
pins=list(csv.DictReader((root/'docs/electronics-pinmap.csv').open()))
assert len(pins)==11
assert len({p['gpio'] for p in pins})==11
assert len({p['signal'] for p in pins})==11
mapping={p['signal']:p for p in pins}
assert mapping['NC']['gpio']=='3'
assert mapping['IR_RX_ADC']['gpio']=='1'
for k in ('MOTOR_IN1','MOTOR_IN2'):
    assert mapping[k]['initial_state']=='LOW'
# Ideal relay self-hold circuit (no welded contact/no stuck ARM)
def relay(guards, arm, prev, powered=True):
    return powered and all(guards) and (arm or prev)
for guards in itertools.product((False,True),repeat=7):
    for arm,prev,powered in itertools.product((False,True),repeat=3):
        q=relay(guards,arm,prev,powered)
        assert not q or (all(guards) and powered)
assert relay([1]*7,True,False)
assert relay([1]*7,False,True)
for i in range(7):
    g=[True]*7;g[i]=False
    assert not relay(g,True,True)
    assert not relay([1]*7,False,False)
assert not relay([1]*7,True,True,False)
# Electrical arithmetic: nominal components, no transient/thermal verification
v_adc=3.3*100/(47+100)
r_th=1e3+(47e3*100e3)/(47e3+100e3)
tau=r_th*100e-9
assert 2.2 < v_adc < 2.3
assert 0.020 > 5*tau
assert (12-1.2)/2200 < .005
assert (24.4-1.2)**2/2200 < .6
assert 12**2/1000 < .6
assert 59/47 < 64/47 < 69/47
assert (3.3*10/11) > 1.5
assert 24.4 < 32 < 35
assert 15 > 12
# M3 screws and pins from mechanical BOM
assert 6+1+2+6==15
assert math.floor(3000/177.5)*5>=70
for name in ('electronics-power.png','electronics-signals.png','electronics-assembly.png'):
    assert (root/'docs'/name).is_file()
print('PASS: 11 distinct GPIO; strap unused; 1024 ideal relay state combinations; 7 break cases; ADC/power arithmetic; mechanical quantities; 3 drawing files.')
print('NOT tested: actual motor, relay timing, contact weld/held ARM, wiring, fit, heat, optical SNR or long run.')
