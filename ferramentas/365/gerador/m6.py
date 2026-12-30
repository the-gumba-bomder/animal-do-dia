# Monta o widget.js da proposta B a partir do anterior: dados dos animais iguais, código de desenho novo.
import json,re,sys,os
O='/home/claude/animal-do-dia/widget/';s=os.popen('git -C /home/claude/animal-do-dia show checkpoint-pre-proposta-b:widget/widget.js').read()
RAMO=os.environ.get('RAMO','feature/proposta-b-refinamento-visual')
cut=lambda a,b,i=0:s[s.index(a,i):s.index(b,s.index(a,i))]
B=json.load(open('blob.json'));G=json.load(open('g.json'));t=open('widget.tpl.js').read()
from spec_poeira import PO,SH
n=lambda k:11 if k=='3B' else int(k)
c=cut('const CORES = {','// O primeiro plano');C=eval(re.sub(r'(\d+): \[',r'"\1": [',c[c.index('{'):c.rindex('}')+1]))
R={'BICHOS':cut('const INAT','// Silhuetas do').rstrip(),
 'CREDITO':re.search(r'PhyloPic( \(domínio público.*?desenhos próprios\))',s)[1],
 'SIL':'\n'.join('  '+''.join(f'{k}:[{v[0]:g},{v[1]},{v[2]}],' for k,v in list(B['sil'].items())[i:i+9]) for i in range(0,len(B['sil']),9)),
 'DEDO':B['sil']['dedo'][3],'BLOB':B['blob'],'ROM':B['rom'],'ITA':B['ita'],'NP':str(B['np']),'NPI':str(B['npi']),
 'CORES':', '.join(f'{k}: '+json.dumps([v[1],v[2],v[4],SH[int(k)]],separators=(",",":")) for k,v in C.items()),
 'POEIRA':', '.join(f'{n(k)}: '+json.dumps(v,separators=(",",":")) for k,v in PO.items()),
 'PAW':cut('const PAW','\n'),'DATAS':cut('const DAY','const START').rstrip(),'CENARIO':cut('const frameOf','\n\nwidget').rstrip(),'RAMO':RAMO,'NOITES':'1'}
assert '"' not in B['blob'] and '\\' not in B['blob']
from urllib.parse import unquote
# endereços das fotos sem os códigos de letra: o widget os repõe
def fio(b):
    b=re.sub(r'(thumb\(|WIKI \+ |INAT \+ )"([^"]+)"',lambda k:k[1]+'"'+unquote(k[2])+'"',b)
    return b.replace('const WIKI = "https://upload.wikimedia.org/wikipedia/commons/", thumb = p => "https://thumb.wikimedia.org/wikipedia/commons/thumb/" + p + "/960px-" + p.split("/").pop();','const WIKI = "https://upload.wikimedia.org/wikipedia/commons/", thumb = p => "https://thumb.wikimedia.org/wikipedia/commons/thumb/" + p + "/960px-" + p.split("/").pop(), plain = u => encodeURI(u).replace(/[()\',]/g, c => "%" + c.charCodeAt(0).toString(16).toUpperCase());')
R['BICHOS']=fio(R['BICHOS'])
def junto(b):  # sem os espaços entre os campos
    return '\n'.join(re.sub(r'"[^"]*"|, | \+ | / ',lambda k:k[0] if k[0][0]=='"' else k[0].strip(),l.strip()) if l.startswith('  [') else l for l in b.split('\n'))
R['BICHOS']=junto(R['BICHOS'])
NB=int(os.environ.get('BASE','70'));li=R['BICHOS'].split('\n');k=[i for i,l in enumerate(li) if l.startswith('  [') or re.match(r'-?\s*\[\d',l)];assert len(k)==70,len(k);R['BICHOS']='\n'.join(l for i,l in enumerate(li) if i not in k[NB:])
t=re.sub(r'@([A-Z0-9]+)@',lambda m:R[m[1]],t)
os.makedirs('out',exist_ok=True);D=sys.argv[1] if len(sys.argv)>1 else 'out';os.makedirs(D,exist_ok=True)
open(D+'/widget.js','w').write(t);print(len(t.encode()),'bytes',t.count('\n'),'linhas')
