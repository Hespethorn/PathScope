import os,sys,json,random,subprocess,time,pathlib
P=pathlib.Path(__file__).resolve().parents[1]; plan=json.loads((P/'protocol/plan.json').read_text()); out=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else P/'raw';out.mkdir(parents=True,exist_ok=True); dest=out/'runs.jsonl'; cpu=min(os.sched_getaffinity(0)); os.sched_setaffinity(0,{cpu}); rng=random.Random(plan['seed'])
with dest.open('x') as f:
 for b in range(16):
  for rep in range(3):
   ks=list('ACO');rng.shuffle(ks); seq='S'+''.join(ks)+'S'; t=time.time_ns(); proc=subprocess.run([str(P/'probe'),seq],capture_output=True,text=True,check=True); rows=[json.loads(x) for x in proc.stdout.splitlines()]; assert ''.join(x['kernel'] for x in rows)==seq
   for i,x in enumerate(rows):
    x.update(block=b,rep=rep,position=i,phase='fit' if b<4 else 'holdout',run_id=f'{b}-{rep}-{i}',selected_cpu=cpu,started_ns=t);f.write(json.dumps(x)+'\n')
   f.flush()
  print('block',b,'done',flush=True);time.sleep(.15)
