"""Compare final redacted PDF-v3 snapshot (experiment v5) with v4.
Frozen features and original evidence weights. Explicit synonym extension
applied to both versions, no refitting. Also retain untouched rubric results.
"""
import json
from metrics import score, read, RUBRIC, P
import metrics
f=json.loads(read('frozen_features.json'))
versions={i:{'resume':read(f'resume_v{i}.txt'),'letter':read(f'letter_v{i}.txt')} for i in (4,5)}
for docs in versions.values():
    docs['combined']=docs['resume']+'\n'+docs['letter']
def scores():
    return {f'v{i}':{k:score(text,f) for k,text in docs.items()} for i,docs in versions.items()}
result={'original':scores()}
equivalent={'layout_segmentation':r'rectilinear polygonal regions|document segmentation (?:software|tools)',
            'benchmarks':r'speech recognition benchmarking workflows|word-error-rate \(WER\) analysis',
            'post_training':r'FLAN-T5 experiments'}
metrics.RUBRIC=[(k,w,(d+'|'+equivalent[k] if d and k in equivalent else d),
                 (a+'|'+equivalent[k] if a and not d and k in equivalent else a))
                for k,w,d,a in RUBRIC]
result['equivalent_markers']=equivalent
result['expanded']=scores()
# Human evidence checks: no inference of truth from text matching.
audit=[
 ('resume','increasing estimated labeling throughput tenfold','Applicant recalls a conservative calculation; original numerical records unavailable for current verification.'),
 ('resume','rectilinear polygonal regions','Historical work notes on Image Snippeter; distinct from annotation throughput project.'),
 ('resume','Church History Department','Historical Document Specialist role, not FamilySearch employment.'),
 ('resume','RWKV Eagle and Finch','Applicant correction; model study only, no model size claim.'),
 ('resume','revisited exploratory FLAN-T5 LoRA experiments','Applicant clarification; no validated fine-tuning performance claim.'),
 ('resume','third-party SVM models for silence detection','Applicant confirms third-party model implementation, in-house model discussed/analyzed but not authored.'),
 ('resume','spaCy, NLTK','Applicant confirms experience; no unsupported proficiency adjective.'),
 ('resume','speech recognition benchmarking workflows using NIST scoring tools','Applicant confirms normalization/scoring and dataset contribution; prior employment records and discussion.'),
 ('letter','increased estimated labeling throughput tenfold','Applicant-attested estimate, no raw proprietary counts.'),
 ('letter','open to relocating for the San Francisco hybrid role','Applicant explicitly confirms relocation viable with spouse.')
]
result['v5_audit']=[{'document':k,'anchor':a,'basis':b,'found':a in versions[5][k]} for k,a,b in audit]
result['v5_anchor_checks_pass']=all(x['found'] for x in result['v5_audit'])
result['audit_note']='Applicant-attested and historical consistency review; not independent verification. Prior v4 statement about presently validated underlying numbers superseded by applicant clarification.'
(P/'scores_v5.json').write_text(json.dumps(result,indent=2)+'\n')
for method in ('original','expanded'):
 print(method)
 for v,docs in result[method].items():
  print(v,[(k,{x:d[x] for x in ['lexical_cosine','requirement_coverage','evidence_strength','evidence_density_per_100_words']}) for k,d in docs.items()])
print('anchor checks',result['v5_anchor_checks_pass'])
