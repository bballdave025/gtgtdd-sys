from pathlib import Path
p = Path(__file__).parent
r = (p/'resume_v0.txt').read_text()
def replace(s, a, b):
    assert a in s, a
    return s.replace(a,b,1)
# Pass 1: move strongest document research forward, remove redundant strengths,
# and make domain-specific accomplishments visible without copying posting prose.
r1 = replace(r, "Applied Machine Learning | Research Engineering | Scientific Computing","Document Analysis | Applied Machine Learning | Research Engineering")
r1 = replace(r1, "Computational scientist and applied machine learning researcher with experience in scientific computing, speech and language technology, computer vision, model evaluation, and research software. Builds reproducible data and evaluation workflows, resolves ambiguous technical problems, and communicates findings across research and engineering teams.","Physicist and applied ML researcher working at the intersection of historical-document imagery, annotation systems, speech recognition and scientific software. Builds reproducible datasets and evaluation tools, investigates failure modes, and brings research code into engineering workflows.")
start = r1.index('SELECTED RESEARCH\n'); end = r1.index('TECHNICAL SKILLS\n')
research = r1[start:end]
r1 = r1[:start] + r1[end:]
r1 = r1.replace('PROFESSIONAL EXPERIENCE\n',research+'PROFESSIONAL EXPERIENCE\n',1)
r1 = r1.replace('TECHNICAL STRENGTHS\nResearch software development, scientific measurement, data-centric AI, and reproducible evaluation.\nExperienced in building tools that support annotation, quality assurance, and engineering handoff.\nPROFESSIONAL EXPERIENCE (CONTINUED)\n','')
(p/'resume_v1.txt').write_text(r1)
# Pass 2: corroborated scale, early-team ownership, candid training/evaluation learning.
r2 = replace(r1,'• Developed and extended object-oriented Java annotation tools supporting image classification, polygonal segmentation, transcription, and XML output; incorporated annotator feedback and checked image/metadata consistency.','• Built and extended Java annotation tools for image classification, polygonal segmentation, transcription and XML output; improved labeling throughput approximately 10x across thousands of images and tens of thousands of zones.')
r2 = replace(r2,'• Built and maintained a Python transcript-normalization', '• Among the first five hires on the newly formed Speech Science and ML team after its VP, and the earliest of that group to arrive.\n• Built and maintained a Python transcript-normalization')
# "hires" is imprecise for a contractor, so use "team members".
r2 = r2.replace('first five hires','first five team members')
r2 = replace(r2,'TECHNICAL SKILLS\n','LLM adaptation | FamilySearch-related volunteer research and independent learning\n• Studied a 14B-parameter language model and the RWKV architecture. Ran exploratory FLAN-T5 LoRA summarization experiments; identified architecture/adapter mismatch and evaluation leakage from reference answers. Exploratory work, not a validated model improvement.\nTECHNICAL SKILLS\n')
(p/'resume_v2.txt').write_text(r2)
# Compress repeated sentences, retain evidence-bearing lines and timeline.
r3 = r2.replace('• Contributed to 27 PHENIX particle-physics publications.\n','')
r3 = r3.replace('• Prepared feasibility and risk analyses for international archival-data initiatives, considering technical constraints, volunteer capacity, privacy, and historical naming conventions.','• Evaluated feasibility and privacy constraints for international archival-data initiatives.')
r3 = r3.replace('• Managed speech datasets at hundreds-of-thousands-of-files scale; investigated difficult errors and helped colleagues troubleshoot research tools and build environments.','• Managed speech datasets at hundreds-of-thousands-of-files scale; debugged research tooling and build environments.')
r3 = r3.replace('• Supported heavy-ion data flow and near-real-time quality assurance at RHIC; collaborated with detector and data-acquisition specialists on production diagnostics.','• Supported RHIC heavy-ion data flow and near-real-time QA with detector and acquisition specialists.')
r3 = r3.replace('• Taught college-level physics and mathematics, explaining technical concepts to students with varied preparation.\n','')
r3 = r3.replace('• Worked on metadata, search, and historical-record problems at the intersection of structured data and archival discovery.\n','')
r3 = r3.replace('• Worked in high-throughput production operations before returning to technical AI work at Amazon AGI Data Services.\n','')
r3 = r3.replace('Programming and systems: Python, Java, C++, SQL/PostgreSQL, Bash/Linux/Unix, Perl, Git, XML/JSON; experience with gcc/g++, make/CMake, gdb and valgrind.','Programming: Python, Java, C++, SQL/PostgreSQL, Bash/Linux, Perl, Git, XML/JSON; gcc/g++, make/CMake, gdb, valgrind.')
r3 = r3.replace('Scientific and ML tools:', 'ML and scientific tools:')
r3 = r3.replace('Public GitHub portfolio: github.com/bballdave025. RMMFB manuscript in preparation; NTEC preregistration and addenda on OSF.\n','')
# Bring volunteer research into selected research section, not employment timeline.
for version in (2,3):
    name=p/f'resume_v{version}.txt'
    s=r2 if version==2 else r3
    a=s.index('LLM adaptation |'); b=s.index('TECHNICAL SKILLS\n')
    llm=s[a:b]; s=s[:a]+s[b:]; s=s.replace('PROFESSIONAL EXPERIENCE\n',llm+'PROFESSIONAL EXPERIENCE\n',1)
    name.write_text(s)
