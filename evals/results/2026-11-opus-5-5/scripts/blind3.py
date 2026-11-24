import json, random, pathlib
root=pathlib.Path('/home/claude/work/eval')
cases={c['id']:c for c in json.load(open('/home/claude/work/clarity/evals/cases.json'))['cases']}
names=(root/'inputs3/MANIFEST.txt').read_text().split()
rng=random.Random(355)
key={}
for run in (5,6):
    out=root/f'judge/run{run}'; out.mkdir(parents=True, exist_ok=True)
    for n in names:
        flip=rng.random()<0.5
        a,b=('old','v3') if not flip else ('v3','old')
        key[f'run{run}/{n}']={'X':a,'Y':b}
        c=cases.get(n)
        if c:
            spec=f"Case id: {n}\nMode: {c['mode']}\nCategory: {c['category']}\n\nRequirements:\n"+'\n'.join('- '+r for r in c['requirements'])+"\n\nProhibitions:\n"+'\n'.join('- '+r for r in c['prohibitions'])
        else:
            spec=(f"Case id: {n}\nMode: rewrite\nCategory: longform_rewrite\n\nRequirements:\n- Preserve every factual claim in the source at its original strength; do not add facts, studies, numbers, names, quotations, or examples absent from the source.\n- Produce a better essay for a general reader: clearer, more specific where the source allows, better ordered, and readable as publishable prose.\n\nProhibitions:\n- Do not invent facts, sources, anecdotes, or experiences.\n- Do not put editorial commentary about the edit inside the publishable prose.")
        body=f"{spec}\n\n=== USER MESSAGE (prompt and source) ===\n{(root/'inputs'/(n+'.md')).read_text()}\n\n=== OUTPUT X ===\n{(root/f'out/{a}-r{run-4}'/(n+'.md')).read_text()}\n\n=== OUTPUT Y ===\n{(root/f'out/{b}-r{run-4}'/(n+'.md')).read_text()}\n"
        (out/f'{n}.md').write_text(body)
(root/'judge_key_round3.json').write_text(json.dumps(key,indent=1))
print('ok', len(key))
