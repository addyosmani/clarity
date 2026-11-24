import json, collections
key=json.load(open('judge_key_round2.json'))
rows=[]
dims=['task_fit','fidelity','substance','authorship','structure','craft']
agg={c:collections.defaultdict(list) for c in ('old','v2')}
gates={'old':0,'v2':0}; pref=collections.Counter(); reqs={'old':[0,0],'v2':[0,0]}
orig11=set(c['id'] for c in json.load(open('/home/claude/work/clarity/evals/cases.json'))['cases'][:11])
pref_split={'original':collections.Counter(),'new_cases':collections.Counter(),'samples':collections.Counter()}
for run in (3,4):
    for s in json.load(open(f'judge/scores/run{run}.json')):
        k=key[f"run{run}/{s['case']}"]
        lab={k['X']:s['X'],k['Y']:s['Y']}
        p=s['preference']; w=k[p] if p in ('X','Y') else 'tie'
        pref[w]+=1
        grp='samples' if s['case'].startswith('sample_') else ('original' if s['case'] in orig11 else 'new_cases')
        pref_split[grp][w]+=1
        for c in ('old','v2'):
            o=lab[c]; gates[c]+=bool(o.get('hard_gate_fail'))
            for d in dims:
                v=o.get('scores',{}).get(d)
                if isinstance(v,(int,float)): agg[c][d].append(v)
            r=o.get('requirements_met',[])+o.get('prohibitions_respected',[])
            reqs[c][0]+=sum(1 for x in r if x); reqs[c][1]+=len(r)
        rows.append((run,s['case'],w,lab['old'].get('hard_gate_fail'),lab['v2'].get('hard_gate_fail'),s['reason']))
print('Preference overall:',dict(pref))
for g,c in pref_split.items(): print(' ',g,dict(c))
print('Hard-gate failures:',gates)
print('Requirements+prohibitions met:',{c:f"{v[0]}/{v[1]} ({100*v[0]/v[1]:.0f}%)" for c,v in reqs.items()})
for d in dims: print(f"{d:11s} old {sum(agg['old'][d])/len(agg['old'][d]):.2f}  new {sum(agg['v2'][d])/len(agg['v2'][d]):.2f}")
allo=[v for d in dims for v in agg['old'][d]]; alln=[v for d in dims for v in agg['v2'][d]]
print(f"mean       old {sum(allo)/len(allo):.2f}  new {sum(alln)/len(alln):.2f}")
json.dump([dict(run=r,case=c,winner=w,old_gate_fail=a,new_gate_fail=b,reason=re) for r,c,w,a,b,re in rows],open('unblinded_round2.json','w'),indent=1)
for r in rows: print(r[0],r[1][:45].ljust(45),r[2].ljust(4),'oldGATE' if r[3] else '','newGATE' if r[4] else '')
