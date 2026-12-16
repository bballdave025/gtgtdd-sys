"""Frozen TF-IDF, transparent requirement rubric and evidence-density comparison.
Run: python metrics.py [--freeze /path/to/retrieved_job_body.txt]
Standard library only. No candidate refitting. The JD feature keys are hashed
and term counts preserved, rather than redistributing the employer's prose.
"""
import re, math, json, hashlib, argparse, unicodedata
from pathlib import Path
from collections import Counter
P=Path(__file__).parent
STOP=set("a an and are as at be been but by can for from had has have i in into is it its my of on or our so that the their them these they this to was we were what when where which who will with would you your".split())
def words(s):
    return re.findall(r"[a-z0-9]+(?:[+#-][a-z0-9+#]+)*",unicodedata.normalize("NFKC",s).lower())
def features(s):
    w=[x for x in words(s) if x not in STOP]
    # Unigrams and adjacent bigrams in the stopword-filtered sequence
    return Counter(hashlib.sha256(x.encode()).hexdigest() for x in w+[a+" "+b for a,b in zip(w,w[1:])])
def read(n): return (P/n).read_text()
def freeze(jd):
    corpus=[features(jd),features(read('resume_v0.txt')),features(read('letter_v0.txt'))]
    vocab=set().union(*corpus)
    df={t:sum(t in c for c in corpus) for t in vocab}
    return {'jd_sha256':hashlib.sha256(jd.encode()).hexdigest(),'n_docs':len(corpus),'document_frequency':df,'jd_counts':dict(corpus[0])}
def vector(c,f):
    return {t:(1+math.log(v))*(1+math.log((1+f['n_docs'])/(1+f['document_frequency'][t]))) for t,v in c.items() if t in f['document_frequency']}
def cosine(x,y):
    return sum(v*y.get(k,0) for k,v in x.items())/(math.sqrt(sum(v*v for v in x.values())*sum(v*v for v in y.values()))) if x and y else 0.
# Fixed criterion IDs, weights and evidence anchors. Each regex describes
# the presence of a substantive evidence marker, not a standalone keyword.
# D: direct evidence of this specific activity; A: related/adjacent evidence.
# No match: not demonstrated; this is not a claim the candidate cannot do it.
RUBRIC=[
 ('doc_images',8,r'annotation (?:software|tools)|3,331 (?:historical-document |labeled )?images|historical imagery',None),
 ('ocr',6,r'evaluated (?:third-party Asian-language OCR|OCR for Asian-language documents)',r'before OCR|recognition system'),
 ('layout_segmentation',6,r'polygonal segmentation|classification, segmentation|segmentation work',None),
 ('hands_on_training',8,None,r'FLAN-T5 LoRA|training and live-service evaluation'),
 ('vlm_training',6,None,None),
 ('post_training',4,None,r'LoRA (?:summarization|work)'),
 ('dataset',10,r'20,000-document|3,331 (?:historical-document |labeled |historical-document images)|speech datasets at hundreds-of-thousands',r'dataset engineering'),
 ('synthetic_data',5,None,None),
 ('benchmarks',7,r'WER\) scoring package|Python (?:evaluation|scoring) package|WER-based scoring',r'model evaluation'),
 ('experiment',8,r'difficult negatives|negative controls|evaluation leakage|reference-answer leakage',r'experimental design|scientific measurement'),
 ('python',7,r'Python (?:transcript-normalization|evaluation|scoring) package|Python/Jupyter annotation tooling|Python/Pandas',r'Python'),
 ('pytorch',5,None,r'PyTorch'),
 ('prod',7,r'production C# integration|production integration into a C#|production C# system',r'engineering handoff'),
 ('latency_cost',3,None,None),
 ('autonomy',5,r'first five',r'independent research|ongoing RMMFB research'),
 ('comm',5,r'technical report|regression tests and documentation|documentation and regression tests|regression testing, documentation',r'technical documentation'),
]
assert sum(x[1] for x in RUBRIC)==100
# Evidence references: assigned conservatively to rubric matches, review
# evidence_notes.md for provenance, gaps, and the new claim correction.
SOURCES={
 'doc_images':'R0/L0','ocr':'R0','layout_segmentation':'R0/L0',
 'hands_on_training':'D/R0 (adjacent only)','vlm_training':'D (architecture study only)',
 'post_training':'D (exploratory only)','dataset':'R0/L0','synthetic_data':'none',
 'benchmarks':'R0/L0','experiment':'R0/L0/D','python':'R0/L0',
 'pytorch':'R0 (listed skill only)','prod':'R0/L0','latency_cost':'none','autonomy':'R0/D',
 'comm':'R0/L0'}
def score(s,f):
    detail={}
    for key,w,d,a in RUBRIC:
        direct=re.search(d,s,re.I) if d else None
        adj=re.search(a,s,re.I) if a else None
        match=direct or adj
        detail[key]={'weight':w,'level':'direct' if direct else 'adjacent' if adj else 'gap',
                     'anchor':match.group() if match else None,'source':SOURCES[key] if match else None}
    coverage=sum(d['weight'] for d in detail.values() if d['level']!='gap')/100
    evidence=sum(d['weight']*(1 if d['level']=='direct' else .5 if d['level']=='adjacent' else 0) for d in detail.values())/100
    n=len(words(s)); c=features(s)
    lex=cosine(vector(c,f), vector(f['jd_counts'],f))
    return {'words':n,'lexical_cosine':round(lex,6),'lexical_ceiling_pass':lex<=.30,
            'semantic_cosine':None,'requirement_coverage':round(coverage,4),
            'evidence_strength':round(evidence,4),
            'evidence_density_per_100_words':round(evidence*10000/n,4),
            'oov_feature_fraction':round(sum(v for k,v in c.items() if k not in f['document_frequency'])/sum(c.values()),4),
            'criterion_details':detail}
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--freeze',type=Path)
    args=ap.parse_args()
    if args.freeze:
        f=freeze(args.freeze.read_text())
        (P/'frozen_features.json').write_text(json.dumps(f,sort_keys=True,separators=(',',':'))+'\n')
    else: f=json.loads(read('frozen_features.json'))
    result={}
    for i in range(4):
        r,l=read(f'resume_v{i}.txt'),read(f'letter_v{i}.txt')
        result[f'v{i}']={'resume':score(r,f),'letter':score(l,f),'combined':score(r+'\n'+l,f)}
    audit=json.loads(read('claim_audit.json'))
    for version,rows in audit['versions'].items():
        checks=[{'anchor':row['anchor'],'found':row['anchor'] in read(row['file']),
                 'supported':row['supported'],'historical':row['historical']} for row in rows]
        result[version]['combined']['claim_audit_pass']=all(
            x['found'] and x['supported'] and not x['historical'].startswith('contradiction') for x in checks)
        result[version]['combined']['audit_checks']=checks
    (P/'scores.json').write_text(json.dumps(result,indent=2)+'\n')
    print('version/document    lex    coverage  evidence  density  words')
    for v,ds in result.items():
        for d,s in ds.items():
            print(f'{v}/{d:8s} {s["lexical_cosine"]:7.3f} {s["requirement_coverage"]:8.2f} {s["evidence_strength"]:9.2f} {s["evidence_density_per_100_words"]:8.2f} {s["words"]:6d}')
if __name__=='__main__': main()
