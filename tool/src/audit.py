import json,sys,pathlib,statistics as st,collections
p=pathlib.Path(sys.argv[1]); data=[json.loads(s) for s in p.read_text().splitlines()]; groups=collections.defaultdict(list)
for x in data:groups[x['block'],x['rep']].append(x)
assert len(data)==240 and len({x['run_id'] for x in data})==240 and len(groups)==48
assert all(len(v)==5 and v[0]['kernel']==v[-1]['kernel']=='S' and set(x['kernel'] for x in v[1:-1])==set('ACO') for v in groups.values())
fit=collections.defaultdict(list); held=collections.defaultdict(list); drift=[]
for (b,r),v in sorted(groups.items()):
 s=(v[0]['cpu_ns']+v[-1]['cpu_ns'])/2; d=abs(v[0]['cpu_ns']-v[-1]['cpu_ns'])/s
 if b>=4:drift.append(d)
 for x in v[1:-1]:(fit if b<4 else held)[x['kernel']].append((x['cpu_ns'],x['cpu_ns']/s))
result={};
for k in 'ACO':
 med=[st.median(x[i] for x in fit[k]) for i in range(2)]; rows={}
 for i,metric in enumerate(['raw_cpu','sentinel_ratio']):
  dev=[abs(x[i]/med[i]-1) for x in held[k]]; rows[metric]={'fit_median':med[i],'pass':sum(d<=.08 for d in dev),'n':len(dev),'max_relative':max(dev),'median_relative':st.median(dev)}
 result[k]=rows
checks={k:len({x['checksum'] for x in data if x['kernel']==k})==1 for k in 'SACO'};aff=all(x['cpu_before']==x['cpu_after']==x['selected_cpu'] for x in data);sent=sum(d<=.08 for d in drift); pmu={k:dict(collections.Counter(str(x[k]) for x in data)) for k in ['cycles_errno','instructions_errno']}; common=all(checks.values()) and aff and sent==36
out={'measurements':len(data),'fit_repetitions':12,'holdout_repetitions':36,'kernels':result,'sentinel':{'pass':sent,'n':36,'max_relative':max(drift),'median_relative':st.median(drift)},'affinity_pass':aff,'checksum_consistency':checks,'pmu_errno_counts':pmu,'raw_gate':common and all(result[k]['raw_cpu']['pass']==36 for k in result),'ratio_gate':common and all(result[k]['sentinel_ratio']['pass']==36 for k in result),'thread_cpu_seconds':sum(x['cpu_ns'] for x in data)/1e9,'wall_seconds_inside_kernels':sum(x['wall_ns'] for x in data)/1e9,'note':'PMU counts valid only if errno=0 and enabled=running>0; ratios do not replace CPU budgets'}
print(json.dumps(out,indent=2))
