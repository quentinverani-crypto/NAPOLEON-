#!/usr/bin/env python3
"""Contrôle automatique : chaque citation « ... » de la synthèse suivie d'une référence [M|Q|H p.N]
est recherchée dans le texte de la page citée.
Usage : check_quotes.py SYNTHESE.md DOSSIER_SOURCES
DOSSIER_SOURCES contient MARCHE.txt, QUANTI.txt, RAPPORT.txt, une page par bloc
"======== DOC PAGE n / N ========". Les résultats « non trouvée » sont à trier à la main :
slogans proposés, intitulés du site, citation rattachée à une autre référence, texte porté par une figure."""
import re,sys,unicodedata,collections
syn=open(sys.argv[1]).read(); src=sys.argv[2]
docs={'M':'MARCHE','Q':'QUANTI','H':'RAPPORT'}; pages={}
for k,d in docs.items():
    t=open(f'{src}/{d}.txt').read()
    for m in re.finditer(rf'======== {d} PAGE (\d+) / \d+ ========\n(.*?)(?=\n======== {d} PAGE|\Z)',t,re.S):
        pages[(k,int(m.group(1)))]=m.group(2)
def norm(s):
    s=unicodedata.normalize('NFKD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.lower().replace('œ','oe'); s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'-\s+','',s)
    return re.sub(r'[^a-z0-9%]+',' ',s).strip()
pn={k:norm(v) for k,v in pages.items()}
def expand(ref):
    out=[]
    for part in re.split(r'[;,]',ref):
        m=re.match(r'(?:p\.)?\s*(\d+)(?:-(\d+))?$',part.strip())
        if m: a=int(m.group(1)); b=int(m.group(2) or a); out+=list(range(a,b+1))
    return out
st=collections.Counter()
for m in re.finditer(r'«\s*([^«»]{12,400}?)\s*»([^«»|\n]{0,160}?)\[([MQH]) (p\.[^\]]+)\]',syn):
    q,doc,ref=m.group(1),m.group(3),m.group(4)
    parts=[x for x in re.split(r'…|\.\.\.',q) if len(x.strip())>10] or [q]
    pl=expand(ref); av=[p for p in pl if (doc,p) in pn]
    if not av: st['pages indisponibles']+=1; continue
    if all(any(norm(x) in pn[(doc,p)] for p in av) for x in parts): st['trouvée']+=1
    else:
        st['non trouvée']+=1
        print(f"L{syn.count(chr(10),0,m.start())+1} [{doc} {ref}] « {q[:110]} »")
print(dict(st))
