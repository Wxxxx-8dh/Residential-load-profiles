from pathlib import Path
import csv, hashlib, math
from collections import defaultdict
ROOT=Path(__file__).resolve().parent
fields=['scenario_id','step','elapsed_hours','hour_of_day','phase_a_kw','phase_b_kw','phase_c_kw','total_residential_kw']
expected={'data/nominal_72h_loads.csv':(20,288),'data/continuous_180d_loads.csv':(1,17280)}
allowed={'README.md','metadata.json','data_dictionary.csv','scenario_manifest.csv','verify_data.py','checksums.sha256',*expected}
actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts}
assert actual==allowed, 'Unexpected or missing files'
for line in (ROOT/'checksums.sha256').read_text().splitlines():
 digest,name=line.split('  ',1)
 assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
for filename,(cases,steps) in expected.items():
 counts=defaultdict(int)
 with (ROOT/filename).open(encoding='utf-8',newline='') as f:
  reader=csv.DictReader(f);assert reader.fieldnames==fields
  for row in reader:
   sid=row['scenario_id'];step=int(row['step']);assert step==counts[sid];counts[sid]+=1
   elapsed=float(row['elapsed_hours']);assert elapsed==step*.25
   assert float(row['hour_of_day'])==(12+elapsed)%24
   power=[float(row[k]) for k in fields[4:]]
   assert all(math.isfinite(v) and v>=0 for v in power)
   assert abs(sum(power[:3])-power[3])<5e-9
 assert len(counts)==cases and all(n==steps for n in counts.values())
 print(filename,'PASS',cases,'cases',sum(counts.values()),'rows')
print('File allowlist, checksums, fields, times and phase totals passed.')
