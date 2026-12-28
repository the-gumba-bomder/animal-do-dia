import json
from urllib.parse import quote
from rows import ROWS,B
R=[list(r) for r in ROWS]; by={r[1]:r for r in R}
def up(n,**k):
    ix=dict(nome=1,sci=2,br=5,onde=6,fato=7,fonte=8,obs=9)
    for a,v in k.items(): by[n][ix[a]]=v
up("Rã-de-vidro",sci="Hyalinobatrachium fleischmanni",br="Não",onde="Do sul do México ao noroeste da América do Sul",fato="Ao dormir, tira de circulação uns 89% dos glóbulos vermelhos e os esconde no fígado. Fica de duas a três vezes mais transparente.",fonte="https://pmc.ncbi.nlm.nih.gov/articles/PMC9984244",obs="")
up("Hidra",sci="Hydra viridissima",br="Sim",onde="Água doce, inclusive no Brasil",fato="As hidras regeneram o corpo cortado e não parecem envelhecer.",obs="",nome="Hidra-verde")
up("Ascídia",sci="Ciona robusta",br="Sim",onde="Várias costas do mundo. No Brasil, de Cabo Frio a Ilha Grande",fato="O adulto parece um tubo mole, mas a larva é um girino parecido com um vertebrado. Provavelmente chegou aqui em navios.",fonte="https://revistas.usp.br/ocr/pt_BR/article/view/224230",obs="Introduzida no Brasil")
up("Anfioxo",onde="Flórida e Golfo do México",obs="")
up("Lesma-do-mar-folha",obs="Nome em português é descritivo")
up("Anêmona-do-mar brasileira",nome="Anêmona-caiçara",obs="")
up("Lula-gigante",br="Sim",onde="Oceano profundo no mundo todo. No Brasil, registros de Sergipe a Santa Catarina",obs="")
up("Lula-vampira",br="Sim",obs=""); up("Água-viva-imortal",br="Não",obs=""); up("Porco-do-mar",br="Não",obs="")
P="""Bicho-preguiça 3.jpg|CC BY-SA 4.0|Daniella Maraschiello
Leontopithecus rosalia - Copenhagen Zoo - DSC09082.JPG|CC0|Daderot
Urutau na cidade 03.jpg|CC BY-SA 4.0|Gastaldon
Gralha Azul no Parque Nacional de Aparados da Serra.jpg|CC BY-SA 4.0|Nilton Firma
TeTuatahianui.jpg|Domínio público|Maungatautari Ecological Island Trust
Panther chameleon (Furcifer pardalis) male Nosy Be.jpg|CC BY-SA 4.0|Charles J. Sharp
Bothrops insularis.jpg|CC BY-SA 4.0|Nayeryouakim
Brachycephalus ephippium02.jpg|CC BY-SA 2.5|Ariovaldo Giaretta
Hyalinobatrachium fleischmanni01a.jpg|CC BY-SA 2.5|Mauricio Rivera Correa
Megalobulimus paranaguensis.jpg|CC BY-SA 3.0|Daniel Cavallari
Standing jaguar.jpg|Domínio público|USFWS
Desmo-Flug-01.jpg|CC BY-SA 4.0|Uwe Schmidt
Harpia harpyja 001 800.jpg|CC BY 3.0|birdphotos.com
Sucuri verde.jpg|CC BY-SA 4.0|MKAMPIS
Phyllomedusa bicolor01a.jpg|CC BY-SA 2.5|Jean-Marc Hero
Schrecklicherpfeilgiftfrosch-01.jpg|CC BY-SA 2.0 de|Wilfried Berns
Myresluger2.jpg|CC BY-SA 3.0|Malene Thyssen
Lobo Guará andando.jpg|CC BY-SA 3.0|Jonathan Wilkins
178 Male African bush elephant in Etosha National Park Photo by Giles Laurent.jpg|CC BY-SA 4.0|Giles Laurent
Giraffe Mikumi National Park.jpg|GFDL 1.2|Muhammad Mahdi Karim
Webs180130-rat.jpg|CC BY-SA 4.0|Kein keen
006 Toco toucan in Encontro das Águas State Park Photo by Giles Laurent (cropped).jpg|CC BY-SA 4.0|Giles Laurent
Eupetomena macroura -Piraju, Sao Paulo, Brazil-8.jpg|CC BY-SA 2.0|Dario Sanches
Struthio camelus - Etosha 2014 (3).jpg|CC BY-SA 4.0|Yathin S Krishnappa
202306 Varanus komodoensis.jpg|CC BY 4.0|James Jolokia
Cynomys ludovicianus (54906540630).jpg|CC BY-SA 4.0|Christian Ursilva
Portrait of a red fox in Rautas fjällurskog (4×3).jpg|CC BY-SA 4.0|ClaudiaTen
Southern burrowing owl (Athene cunicularia cunicularia) Colonia.jpg|CC BY-SA 4.0|Charles J. Sharp
Thamnophis sirtalis sirtalis Wooster.jpg|Domínio público|Wilson44691
Tuatara (5205719005).jpg|CC BY 2.0|Sid Mosdell
Polar Bear - Alaska (cropped).jpg|CC BY-SA 3.0|Alan Wilson
Vulpes lagopus in Iceland (cropped 3).jpg|CC0|Jonatan Pie
Bubo scandiacus male Muskegon.jpg|CC BY-SA 2.0|Bill Bouton
Aptenodytes forsteri -Snow Hill Island, Antarctica -adults and juvenile-8.jpg|CC BY 2.0|Ian Duffy
Lithobates sylvaticus (Woodfrog).jpg|CC BY 2.0|Brian Gratwicke
Fennec Fox Vulpes zerda.jpg|CC BY 2.0|Drew Avery
Camelus dromedarius in Nuweiba.jpg|CC BY-SA 3.0|Florian Prischl
Thornydevil.jpg|CC BY-SA 3.0|Bäras
Irbis4.JPG|Domínio público|Irbis1983
Ochotona princeps rockies.JPG|Domínio público|sevenstar
071 Wild marmot at Grand Muveran Nature Reserve Photo by Giles Laurent.jpg|CC BY-SA 4.0|Giles Laurent
AndeanCondorMale.jpg|CC BY-SA 3.0|Greg Hume
Amazonas-Flussdelfin Orinoko3.jpg|CC BY-SA 2.0 de|Oceancetaceen
Duck-billed platypus (Ornithorhynchus anatinus) Scottsdale.jpg|CC BY-SA 4.0|Charles J. Sharp
Yacare Caiman (Caiman Yacare) - Flickr - berniedup.jpg|CC BY-SA 2.0|Bernard DUPONT
Axolotl ganz.jpg|CC BY-SA 3.0|LoKiLeCh
inat:6867265/large.jpg|CC BY-NC|danrabosky
Arapaima gigas at Beijing aquarium.JPG|CC BY-SA 3.0|Shizhao
inat:381937117/large.jpeg|CC BY-NC|Vincent Rufray
Petromyzon marinus.001 - Aquarium Finisterrae.jpg|CC BY-SA 4.0|Fernando Losada Rodríguez
Hydra viridissima 280554451.jpg|CC BY 4.0|Sean Hartnett
inat:216665512/large.jpg|CC BY-NC|Alexandra Noyes
inat:429511185/large.jpeg|CC BY-NC|Squidpastry
inat:173117031/large.jpg|CC BY|Pauline Walsh Jacobson
Octopus insularis.jpg|CC0|Andra Waagmeester
Elysia-chlorotica-body.jpg|CC BY 4.0|Karen N. Pelletreau et al.
inat:637100364/large.jpg|CC BY-NC|Bioedilson
Millepora alcicornis (Branching Fire Coral).jpg|CC BY-SA 3.0|Nick Hobgood
inat:469164875/large.jpg|CC BY-NC|Victória Campos
Corallium rubrum (Linnaeus, 1758) 11.jpg|CC BY-SA 3.0|Géry PARENT
Encope emarginata by Lucas Lopes - 398448422.jpeg|CC BY 4.0|Lucas Lopes
Oreaster reticulatus - Turner Brockman - 753529394.jpeg|CC BY-SA 4.0|Turner Brockman
Echinometra lucunter.jpg|CC BY-SA 4.0|Hans Hillewaert
Pycnopodia helianthoides SLO CA.jpg|CC BY 2.0|Jerry Kirkhart
Coelacanth off Pumula on the KwaZulu-Natal South Coast, South Africa, on 22 November 2019.png|CC BY 4.0|Bruce A.S. Henderson
Giant squid Ranheim.jpg|CC BY 2.0|NTNU Vitenskapsmuseet
MBNMS juvenile vampire squid (49041024167).jpg|Domínio público|National Marine Sanctuaries
Turritopsisdohrnii.jpeg|CC0|Karen J. Osborn
Gorgeucnemis.jpeg|Domínio público|NOAA
Scotoplanes globosa and crab.jpg|CC BY-SA 3.0|NOAA/MBARI""".split("\n")
assert len(P)==70==len(R)
out=[]
for i,(r,p) in enumerate(zip(R,P),1):
    f,l,a=p.rsplit("|",2)
    u="https://inaturalist-open-data.s3.amazonaws.com/photos/"+f[5:] if f.startswith("inat:") else "https://commons.wikimedia.org/wiki/Special:FilePath/"+quote(f)+"?width=640"
    out.append(dict(id=i,bioma=r[0],nome=r[1],cientifico=r[2],filo=r[3],grupo=r[4],brasil=r[5]=="Sim",onde=r[6],fato=r[7],fonte=r[8],aviso=r[9] or None,foto=u,foto_licenca=l,foto_autor=a))
json.dump(dict(biomas={str(k):v.split(". ",1)[1] for k,v in B.items()},animais=out),open("pacote/animais.json","w"),ensure_ascii=False,indent=1)
from collections import Counter
print(Counter(x['brasil'] for x in out),Counter(x['bioma'] for x in out)); 
for x in out: print(x['id'],x['nome'],'|',x['foto'].split('/')[-1][:45] if 'inat' not in x['foto'] else x['foto'][-22:])
