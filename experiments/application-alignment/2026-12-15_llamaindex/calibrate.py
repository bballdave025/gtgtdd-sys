"""Lexical diagnostics: no universal threshold. Frozen feature-level controls;
optionally compare exact word sequences against the private posting body.
"""
import argparse, difflib, hashlib, json, random, statistics
from collections import Counter
from pathlib import Path
from metrics import P, read, features, vector, cosine, words

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--jd',type=Path)
    a=p.parse_args()
    frozen=json.loads(read('frozen_features.json'))
    jd=Counter(frozen['jd_counts'])
    jvec=vector(jd,frozen)
    jd_pool=sorted(jd.elements())
    s3=read('resume_v3.txt')+'\n'+read('letter_v3.txt')
    s4=read('resume_v4.txt')+'\n'+read('letter_v4.txt')
    docs={f'v{i}/{kind}':read(f'{kind}_v{i}.txt') for i in range(5) for kind in ['resume','letter']}
    docs.update({'v3/combined':s3,'v4/combined':s4})
    result={'lexical':{k:round(cosine(vector(features(s),frozen),jvec),6) for k,s in docs.items()},
            'jd_self':round(cosine(jvec,jvec),6),'seed':151226,'trials':40,
            'controls_note':'Random samples from the posting feature multiset appended to v4 feature counts. Ratio is fraction of posting feature occurrences added, not percent of application prose. A synthetic sensitivity control, not calibration to hiring or cloning outcomes.'}
    base=features(s4)
    rng=random.Random(result['seed'])
    result['feature_injection']={}
    for frac in (0,.05,.10,.25,.50,1):
        n=round(frac*len(jd_pool))
        sims=[cosine(vector(base+Counter(rng.sample(jd_pool,n)),frozen),jvec) for _ in range(40)]
        result['feature_injection'][str(frac)]={'median':round(statistics.median(sims),6),'min':round(min(sims),6),'max':round(max(sims),6)}
    if a.jd:
        text=a.jd.read_text()
        assert hashlib.sha256(text.encode()).hexdigest()==frozen['jd_sha256'],'Different JD snapshot'
        jw=words(text)
        def shingles(ws,n): return set(tuple(ws[i:i+n]) for i in range(max(0,len(ws)-n+1)))
        js=shingles(jw,5)
        result['phrase_overlap']={}
        for k,s in docs.items():
            w=words(s); ss=shingles(w,5)
            longest=difflib.SequenceMatcher(None,w,jw,autojunk=False).find_longest_match().size
            result['phrase_overlap'][k]={'longest_exact_word_run':longest,'matching_unique_5grams':len(js&ss),'unique_5grams':len(ss),'fraction':round(len(js&ss)/max(1,len(ss)),6)}
    # Preserve original optional diagnostics if re-running without raw JD.
    elif (P/'calibration.json').exists():
        prev=json.loads(read('calibration.json'))
        if 'phrase_overlap' in prev:
            result['phrase_overlap']=prev['phrase_overlap']
            result['phrase_overlap_note']='Prior raw-JD diagnostic retained; supply --jd to recompute.'
    (P/'calibration.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
