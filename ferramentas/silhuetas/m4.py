import json,re,urllib.parse as U
F='/home/claude/animais/pacote/animal-w4/widget.js';s=open('/home/claude/animais/pacote/animal-w3/widget.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
A={a['id']:a for a in json.load(open('/home/claude/animais/pacote/animais.json'))['animais']}
P=json.load(open('/home/claude/animais/sil/novos.json'))
# id: chave, cm por ponto, tamanho, o que mede, silhueta, foto, razão
W='W';T='T';I='I'
D={26:('cao',.094,'40 cm','sem a cauda','v26',T,'e/e7/Cynomys_ludovicianus_%2854906540630%29.jpg',6000,4000),
27:('raposa',.129,'40 cm','até o ombro','v27',T,'c/ce/Portrait_of_a_red_fox_in_Rautas_fj%C3%A4llurskog_%284%C3%973%29.jpg',3840,2880),
28:('buraqueira',.048,'24 cm','de comprimento','v28',T,'b/be/Southern_burrowing_owl_%28Athene_cunicularia_cunicularia%29_Colonia.jpg',5851,3901),
29:('liga',.081,'55 cm','de comprimento','v29',T,'f/f7/Thamnophis_sirtalis_sirtalis_Wooster.jpg',3384,2820),
30:('tuatara',.1,'60 cm','de comprimento','v30',T,'7/70/Tuatara_%285205719005%29.jpg',1080,864),
31:('polar',.5,'1,45 m','até o ombro','v31',W,'6/66/Polar_Bear_-_Alaska_%28cropped%29.jpg',563,565),
32:('artica',.0875,'28 cm','até o ombro','v32',T,'d/dc/Vulpes_lagopus_in_Iceland_%28cropped_3%29.jpg',3115,3853),
33:('neves',.094,'60 cm','de comprimento','v33',T,'8/84/Bubo_scandiacus_male_Muskegon.jpg',1024,768),
34:('pinguim',.23,'1,15 m','de comprimento','v34',W,'a/a3/Aptenodytes_forsteri_-Snow_Hill_Island%2C_Antarctica_-adults_and_juvenile-8.jpg',872,1400),
35:('ra',.0128,'6 cm','de corpo','v35',T,'7/76/Lithobates_sylvaticus_%28Woodfrog%29.jpg',3988,2726),
36:('feneco',.08,'39 cm','de corpo','v36',T,'9/9f/Fennec_Fox_Vulpes_zerda.jpg',3197,2477),
37:('dromedario',.615,'2 m','até o ombro','v37',T,'c/c4/Camelus_dromedarius_in_Nuweiba.jpg',3872,2592),
38:('diabo',.04,'20 cm','com a cauda','v38',T,'7/72/Thornydevil.jpg',1587,942),
39:('leopardo',.26,'56 cm','até o ombro','v39',T,'a/a5/Irbis4.JPG',1575,1181),
40:('pika',.038,'19 cm','de corpo','v40',T,'5/5e/Ochotona_princeps_rockies.JPG',1313,1072),
41:('marmota',.1,'55 cm','sem a cauda','v41',T,'9/9d/071_Wild_marmot_at_Grand_Muveran_Nature_Reserve_Photo_by_Giles_Laurent.jpg',4103,2737),
42:('condor',.6,'3 m','de asa a asa','v42',T,'b/b9/AndeanCondorMale.jpg',3137,3925),
43:('boto',.46,'2,3 m','de comprimento','v43',T,'9/99/Amazonas-Flussdelfin_Orinoko3.jpg',2608,1952),
44:('ornitorrinco',.1,'50 cm','de comprimento','v44',T,'1/1a/Duck-billed_platypus_%28Ornithorhynchus_anatinus%29_Scottsdale.jpg',5022,3348),
45:('jacare',.5,'2,5 m','de comprimento','v45',T,'c/c9/Yacare_Caiman_%28Caiman_Yacare%29_-_Flickr_-_berniedup.jpg',5472,2505),
46:('axolote',.039,'23 cm','de comprimento','v46',T,'0/00/Axolotl_ganz.jpg',2178,1215),
47:('poraque',.333,'2,5 m','no máximo','v47',I,'6867265/large.jpg',1024,768),
48:('pirarucu',.4,'2 m','de comprimento','v48',T,'e/e8/Arapaima_gigas_at_Beijing_aquarium.JPG',2853,1436),
49:('piramboia',.25,'1,25 m','no máximo','v49',I,'381937117/large.jpeg',1024,661),
50:('lampreia',.115,'1,2 m','no máximo','v50',T,'b/bc/Petromyzon_marinus.001_-_Aquarium_Finisterrae.jpg',1280,960),
51:('hidra',.0024,'1 cm','de corpo','v51b',T,'0/0d/Hydra_viridissima_280554451.jpg',1396,1861),
52:('ascidia',.024,'12 cm','de altura','v52',I,'216665512/large.jpg',1024,982),
53:('anfioxo',.012,'6 cm','no máximo','v53',I,'429511185/large.jpeg',1024,684),
54:('vieira',.03,'15 cm','no máximo','v54',I,'173117031/large.jpg',960,720),
55:('polvo',.09,'53 cm','no máximo','v55',T,'b/ba/Octopus_insularis.jpg',2048,1155),
56:('lesma',.006,'3 cm','de comprimento','v56',T,'f/f8/Elysia-chlorotica-body.jpg',1024,1162),
57:('cerebro',.2,'1 m','de largura','v57',I,'637100364/large.jpg',1024,768),
58:('fogo',0,'50 cm','de altura','v58',T,'9/9c/Millepora_alcicornis_%28Branching_Fire_Coral%29.jpg',1800,2400),
59:('anemona',.027,'8 cm','de base','v59',I,'469164875/large.jpg',576,1024),
60:('vermelho',.053,'20 cm','de altura','v60',T,'3/3a/Corallium_rubrum_%28Linnaeus%2C_1758%29_11.jpg',3071,2131),
61:('bolacha',.024,'12 cm','de diâmetro','v61',T,'9/91/Encope_emarginata_by_Lucas_Lopes_-_398448422.jpeg',2048,2048),
62:('almofada',.1,'50 cm','no máximo','v62',T,'2/25/Oreaster_reticulatus_-_Turner_Brockman_-_753529394.jpeg',2048,1536),
63:('ourico',.016,'8 cm','de diâmetro','v63',W,'c/cd/Echinometra_lucunter.jpg',640,480),
64:('girassol',.2,'1 m','no máximo','v64',T,'8/8d/Pycnopodia_helianthoides_SLO_CA.jpg',2000,1333),
65:('celacanto',.4,'2 m','no máximo','v65',T,'b/b7/Coelacanth_off_Pumula_on_the_KwaZulu-Natal_South_Coast%2C_South_Africa%2C_on_22_November_2019.png',963,578),
66:('lula',2.4,'12 m','com os tentáculos','v66',T,'3/3c/Giant_squid_Ranheim.jpg',1161,1742),
67:('vampira',.06,'30 cm','no máximo','v67',T,'1/12/MBNMS_juvenile_vampire_squid_%2849041024167%29.jpg',1080,1080),
68:('medusa',.0019,'4,5 mm','de diâmetro','v68',T,'e/e2/Turritopsisdohrnii.jpeg',5616,3744),
69:('cesto',.117,'14 cm','de disco','v69',T,'f/f7/Gorgeucnemis.jpeg',1214,896),
70:('porco',.035,'15 cm','no máximo','v70',T,'7/7b/Scotoplanes_globosa_and_crab.jpg',1920,1080)}
curto={'Leopardo-das-neves':0}
q=lambda x:json.dumps(x,ensure_ascii=False)
i=s.index('const BICHOS = [\n');j=s.index('\n];',i)
old=s[i:j].split('\n')[1:];B={}
for l in old:
    b=int(re.match(r'  \[(\d+),',l)[1])
    if any(n in l for n in ('"Tamanduá-bandeira"','"Tucano-toco"','"Lobo-guará"','"Beija-flor-tesoura"')): l=l.replace('[3,','[11,',1);b=11
    B.setdefault(b,[]).append(l)
sil=''
for k,(key,cm,dim,what,v,src,p,w,h) in D.items():
    a=A[k];pts=P[v];X=max(x for x,_ in pts);Y=max(y for _,y in pts)
    if k==58: cm=round(50/Y,4)
    sil+=f'  {key}: [{cm}, {X}, {Y}, "M'+'L'.join(f'{x} {y}' for x,y in pts)+'Z"],\n'
    url={T:f'thumb("{p}")',W:f'WIKI + "{p}"',I:f'INAT + "{p}"'}[src]
    B.setdefault(a['bioma'],[]).append('  ['+', '.join([str(a['bioma']),q(a['nome']),q(a['cientifico']),q(a['fato']),q(a['onde']),url,f'{w} / {h}',q(key),q(dim),q(what)])+'],')
# espalha cada bioma pelos 70 dias, sem repetir em dias seguidos; a onça continua em 28/12
print({b:len(v) for b,v in B.items()})
left={b:list(v) for b,v in B.items()};tot={b:len(v) for b,v in B.items()};out=[left[2].pop(0)];seq=[2]
while len(out)<70:
    c=[b for b in left if left[b] and b!=seq[-1]];n=len(out)+1
    # o bioma mais atrasado em relação à sua parte
    b=max(c,key=lambda b:(n*tot[b]/70-(tot[b]-len(left[b])),tot[b]))
    out.append(left[b].pop(0));seq.append(b)
assert all(a!=b for a,b in zip(seq,seq[1:]+seq[:1])),seq
print(seq)
s=s[:i]+'const BICHOS = [\n'+'\n'.join(out)+s[j:]
r('três biomas, a floresta, a selva e a savana, em dias alternados','70 animais em 11 cenários, sem repetir cenário em dias seguidos')
r('partes-v2/bioma-0"','partes-v2/bioma-"');r('vidro/bioma-0"','vidro/bioma-"')
r('const WIKI =','const slug = b => b === 11 ? "03b" : String(b).padStart(2, "0"); // o Cerrado, 3B, é o 11\nconst INAT = "https://inaturalist-open-data.s3.amazonaws.com/photos/";\nconst WIKI =')
r('FUNDO + bioma +','FUNDO + slug(bioma) +');r('VIDRO + bioma +','VIDRO + slug(bioma) +')
r('// Silhuetas do PhyloPic (domínio público, menos o morcego, de Roberto Díaz Sibaja, a preguiça, de Sarah Werning, e o mico, de Kai R. Caspar, os 3 em CC BY 3.0; o urutau é desenho próprio)','// Silhuetas do PhyloPic (domínio público, menos, em CC BY 3.0, o morcego e a piramboia, de Roberto Díaz Sibaja, a preguiça, de Sarah Werning, o mico, de Kai R. Caspar, e o condor, de Mark P. Witton e Darren Naish, e, em CC BY 4.0, a coruja-buraqueira, de Caleb M. Gordon, e o jacaré, de David Stanley; urutau, diabo-espinhoso, coral-cérebro, coral-de-fogo, bolacha, estrela-cesto e dedo são desenhos próprios)')
r('  pessoa: [',sil+'  dedo: [0.01, 160, 300, "M0 300L0 85C0 30 30 0 80 0C130 0 160 30 160 85L160 300ZM38 60L38 110C38 135 122 135 122 110L122 60C122 10 38 10 38 60ZM48 108L48 62C48 24 112 24 112 62L112 108C112 124 48 124 48 108Z"],\n  pessoa: [')
r('["#6B2A12", "#2E1207"]] };','''["#6B2A12", "#2E1207"]],
  4: ["#F1EDDC", "#20262B", "#3B4030", "#FFE2A0", ["#5A6470", "#4A4F35"]], 5: ["#EDF5FA", "#04162C", "#17324A", "#FFE2A0", ["#0C2544", "#3E5F7C"]], 6: ["#F8E3D2", "#2B0F1C", "#54261A", "#FFE2A0", ["#5A2233", "#8E4526"]],
  7: ["#EAF1FA", "#0A1B3B", "#1F3352", "#FFE2A0", ["#26427A", "#3B4557"]], 8: ["#EEF5E3", "#1C2A16", "#2C3E22", "#FFE2A0", ["#4C5F3B", "#2E4120"]], 9: ["#E6F7F3", "#04263A", "#0B3E4A", "#FFE2A0", ["#0C4A66", "#0B5A5C"]],
  10: ["#D3E5F2", "#03142B", "#08284A", "#F2C46C", ["#0B3563", "#0A2338"]], 11: ["#F6E1C6", "#2E1007", "#4A230E", "#FFE2A0", ["#7A2C12", "#4A2209"]] };''')
r('fade("#000000", 0.75)','fade("#000000", 0.85)')
r('// A escala: a pessoa de 1,70 m, ou a mão de 18 cm para os pequenos, e','// A escala: a pessoa de 1,70 m, a mão de 18 cm para os pequenos ou a ponta de um dedo para os minúsculos, e')
r('const big = SIL[key][0] * 500 > 70, ref = SIL[big ? "pessoa" : "mao"], pet = SIL[key];','const cm = SIL[key][0] * 500, [who, tag, aloud] = cm > 70 ? ["pessoa", "Pessoa: 1,70 m", "uma pessoa de 1,70 metro"] : cm > 1.3 ? ["mao", "Mão: 18 cm", "uma mão de 18 centímetros"] : ["dedo", "Dedo: 1,6 cm", "a ponta de um dedo, de 1,6 centímetro de largura"], ref = SIL[who], pet = SIL[key];')
r('${big ? "uma pessoa de 1,70 metro" : "uma mão de 18 centímetros"}','${aloud}')
r('big ? "Pessoa: 1,70 m" : "Mão: 18 cm"','tag')
r('h * 0.24)), w - 12)','h * 0.24)), w - 12, h - 11)')
r('Oceano profundo no mundo todo. No Brasil, registros de Sergipe a Santa Catarina','Mar profundo no mundo todo. No Brasil, de Sergipe a Santa Catarina')
r('No início do desenvolvimento, descarta','Ainda embrião, descarta')
r('maxLines: 7 })','maxLines: 9 })')
assert not re.search(r'\bbig\b',s)
AB=[chr(c) for c in range(35,127) if c!=92]
i=s.index('const SIL = {');j=s.index('\n};',i);b=s[i:j]
def enc(m):
    pts=[tuple(map(int,p.split())) for p in m[1].split('L')];o=''
    for x,y in pts:
        assert 0<=x<=500 and 0<=y<=500;v=y*501+x;o+=AB[v//8281]+AB[v//91%91]+AB[v%91]
    return '"'+o+'"'
b=re.sub(r'"M([\d L]+)Z"',enc,b);assert b.count('"M')<=3,b.count('"M')
s=s[:i]+b+s[j:]
r('altura, caminho].','altura, pontos em 3 letras cada].')
r('const TITULO =','// Um desenho: caminho pronto (o dedo) ou pontos em 3 letras, base 91, com x e y de 0 a 500.\nconst drawing = t => t[1] === "0" && t[2] === " " ? t : "M" + Array.from({ length: t.length / 3 }, (_, i) => { const v = (cod(t, i * 3) * 91 + cod(t, i * 3 + 1)) * 91 + cod(t, i * 3 + 2); return v % 501 + " " + Math.floor(v / 501); }).join("L") + "Z";\nconst TITULO =')
r('Path(a[3])','Path(drawing(a[3]))')
open(F,'w').write(s)
j=json.load(open('/home/claude/animais/pacote/animal-w3/widget.json'))
j['hosts'].append('inaturalist-open-data.s3.amazonaws.com')
j['prompt']+=' Change: incluir os biomas 3B e 4 a 10 com todos os animais, 70 no total, e a ponta de um dedo como escala dos minúsculos.'
json.dump(j,open('/home/claude/animais/pacote/animal-w4/widget.json','w'),ensure_ascii=False,indent=1)
print(len(s.encode()),s.count('\n'))
