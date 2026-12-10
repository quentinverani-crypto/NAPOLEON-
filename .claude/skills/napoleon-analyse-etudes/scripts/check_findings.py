# Contrôle des rapports de vérificateurs : chaque citation « ... » des lignes "Source :" doit se retrouver
# dans le texte source (page indiquée si possible, sinon ailleurs dans le document).
import re,sys,unicodedata
# Usage : check_findings.py DOC FICHIER_SOURCE.txt RAPPORT_DU_VERIFICATEUR.md   (DOC = MARCHE | QUANTI | RAPPORT)
doc=sys.argv[1]
src=open(sys.argv[2]).read()
pages={int(m.group(1)):m.group(2) for m in re.finditer(rf'======== {doc} PAGE (\d+) / \d+ ========\n(.*?)(?=\n======== {doc} PAGE|\Z)',src,re.S)}
def norm(s):
    s=unicodedata.normalize('NFKD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.lower().replace('œ','oe'); s=re.sub(r'-\s+','',s)
    return re.sub(r'[^a-z0-9%]+',' ',s).strip()
pn={k:norm(v) for k,v in pages.items()}
allt=' '.join(pn[k] for k in sorted(pn))
f=open(sys.argv[3]).read()
cur=None; res=[]
for line in f.split('\n'):
    h=re.match(r'### (\S+)',line)
    if h: cur=h.group(1)
    if line.strip().startswith('- Source'):
        for q in re.findall(r'«\s*([^«»]{15,}?)\s*»',line):
            parts=[x for x in re.split(r'\[…\]|\[\.\.\.\]|…',q) if len(norm(x))>12]
            for x in parts:
                nx=norm(x)
                where=[k for k,t in pn.items() if nx in t]
                if not where:
                    # recouvrement par 4-grammes (entrelacement de colonnes)
                    w=nx.split(); g=[' '.join(w[i:i+4]) for i in range(max(1,len(w)-3))]
                    cov=sum(1 for y in g if y in allt)/len(g)
                    res.append((cur,'ABSENT' if cov<0.6 else f'partiel {cov:.2f}',x[:110]))
                else: res.append((cur,'ok p.'+','.join(map(str,where[:3])),''))
ok=sum(1 for r in res if r[1].startswith('ok')); print(doc,'citations de source dans le rapport :',len(res),'| retrouvées mot pour mot :',ok)
for r in res:
    if not r[1].startswith('ok'): print('  ',r)
