from pathlib import Path
import csv
p=Path(__file__).resolve().parents[1]/"partitions.csv"
rows={r[0]:(int(r[3],16),int(r[4],16)) for r in csv.reader(p.read_text().splitlines()) if r and not r[0].startswith("#")}
assert rows["nvs"]==(0x9000,0x5000)
assert rows["otadata"]==(0xE000,0x2000)
assert rows["app0"][0]==0x10000
assert rows["wcnvs"][1]>=65536
assert rows["app0"][1]==rows["app1"][1]
for a,b in zip(sorted(rows.values()),sorted(rows.values())[1:]):assert a[0]+a[1]<=b[0]
assert rows["coredump"][0]+rows["coredump"][1]<=0x400000
print("Partition layout: standard Arduino upload offsets, dedicated NVS, equal OTA slots, no overlap PASS")
