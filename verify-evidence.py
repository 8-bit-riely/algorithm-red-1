from pathlib import Path
import csv,hashlib,json,re
p=Path(__file__).resolve().parent
def ld(f):return json.loads((p/f).read_bytes())
def sha(f):return hashlib.sha256((p/f).read_bytes()).hexdigest()
a=ld('AUDIT-INDEX.json')
assert not a['omissions'],a['omissions']
for path,h in a['pinned_files']:assert sha(path)==h,path
ids=set();shot_total=0
for name,expected,n,roster_path in [
 ('Garnet42',42,800,'JOBS.json'),
 ('Emerald32',32,800,'JOBS.json'),
 ('Emerald50',50,1200,'PROVIDER_FINAL_RECONCILIATION.json')]:
 camp=p/'03-hardware'/name
 proof=a['proofs'][name];assert len(proof)==expected
 roster=json.loads((camp/roster_path).read_text())
 rows=roster.get('jobs') or roster['rows']
 assert set(proof)=={r.get('id') or r['jobId'] for r in rows}
 assert all(r['status']=='completed' for r in rows)
 assert not (set(proof)&ids);ids.update(proof)
 for job,rec in proof.items():
  f=ld(rec['proof'])
  assert sha(rec['proof'])==rec['proof_sha256'] and f['jobId']==job
  assert f['physicalMeasurement'] and f['shots']==n
  assert sum((f.get('counts') or f['logicalCounts']).values())==sum(f['rawCounts'].values())==n
  assert rec['raw'] and sha(rec['raw'])==rec['raw_sha256']==f['selectedRawResultSha256']
 shot_total+=expected*n
 print(f'{name}: {expected} provider jobs, {expected*n:,} shots and raw proof hashes')
base=Path('03-hardware/Sirius30')
rows=ld(base/'data/final-provider-job-audit.json')['jobs'];assert len(rows)==30 and all(x['status']=='completed' for x in rows)
assert not (ids&{x['id'] for x in rows});ids.update(x['id'] for x in rows)
assert sum(json.loads(x['parameters'])['shots'] for x in rows)==18000
with (p/base/'data/job-summary.csv').open() as f: summary=list(csv.DictReader(f))
assert len(summary)==30
for r in summary:
 slot=f"S{int(r['slot']):02}"
 lr=ld(base/'data'/f'{slot}-qiskit-result.json')
 assert lr['job_id']==r['job_id'] and lr['success'] and lr['backend_name']=='QPU-SIRIUS-24PQ'
 assert sum(lr['results'][0]['data']['counts'].values())==600
 assert sha(base/'raw'/f'{slot}-provider-result.json')==r['raw_result_sha256']
 if sha(base/'circuits'/f'{slot}.qasm3')!=r['source_sha256']:
  # The archive may pin the transport QPY rather than the text circuit.
  assert sha(base/'circuits'/f'{slot}.qpy')==r['source_sha256'],slot
shot_total+=18000
print('Sirius30: 30 provider jobs, 18,000 shots and raw result hashes')
assert len(ids)==154 and shot_total==137200
m=ld('03-hardware/Garnet42/learning-audit/M04_THREE_LEARNING_EPISODES.json')
child=sha('04-q256-B105/B105-CHECKPOINT.json');assert child==m['retainedFinalSha256']
assert m['physicalLearningJobs']==18 and m['physicalLearningShots']==14400 and m['primaryUpdateCount']==3
parent=m['initialParentSha256']
for ep in m['episodes']:
 assert ep['parent']['sha256']==parent
 parent=ep['retainedChild']['sha256']
 for j in ep['physicalJobs']:
  assert a['proofs']['Garnet42'][j['jobId']]['proof_sha256']==j['proof']['sha256']
assert parent==child
q=ld('01-q128/q128/profile.json')
v=sha('01-q128/q128/version.json')
assert q['quantumParameters']==128 and q['sourceOrigin']=='retained-aer128' and v==ld('01-q128/lineage/RETENTION_MEASUREMENTS.json')['retention']['versionSha256']
assert not any(re.search(r'golay|(?i:private\.dpapi)|(^|/)(GRANT|AUTHORITY|TOKEN|SECRET)\.',f.as_posix(),re.I) for f in p.rglob('*'))
print('B105: 3 retained children and 18 physical learning jobs; q128 lineage separate')
