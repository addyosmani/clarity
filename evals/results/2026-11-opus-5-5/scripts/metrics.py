import pathlib,re,statistics,json
root=pathlib.Path('/home/claude/work/eval')
names=(root/'inputs/MANIFEST.txt').read_text().split()
leak=re.compile(r"\b(the (source|draft|original) (does not|doesn't|did not|never)|this (rewrite|edit) (should|cannot|can't|does not))",re.I)
out={}
for cond in ['old-r1','old-r2','new-r1','new-r2','v2-r1','v2-r2']:
    w=[];tk=0;lk=0;bold=0
    for n in names:
        t=(root/'out'/cond/(n+'.md')).read_text()
        w.append(len(t.split())); tk+=t.count('[TK'); lk+=len(leak.findall(t)); bold+=len(re.findall(r"\*\*[^*]+\*\*",t))
    out[cond]=dict(total_words=sum(w),median_words=statistics.median(w),tk_markers=tk,leak_phrases=lk,bold_spans=bold)
for k,v in out.items(): print(k,v)
json.dump(out,open(root/'metrics.json','w'),indent=1)
