W = "https://en.wikipedia.org/wiki/"
B = {1: "1. Florestas & Dossel", 2: "2. Selva Úmida de Planície", 3: "3. Savana & Cerrado", 4: "4. Campos Temperados & Tocas",
     5: "5. Tundra, Taiga & Gelo", 6: "6. Deserto & Pedras Quentes", 7: "7. Picos & Montanhas", 8: "8. Rios, Várzeas & Pântanos",
     9: "9. Costões, Manguezais & Recifes", 10: "10. Oceano Aberto & Abismo"}
# bioma | nome | científico | filo | grupo | Brasil | onde vive | curiosidade | fonte | observação
R = """
1|Preguiça-comum|Bradypus variegatus|Cordados|Mamíferos|Sim|Florestas da América Central e do Sul|O verde do pelo não é pigmento: são algas. A preguiça as engole ao se limpar e ganha açúcares e gorduras extras.|Three-toed_sloth|
1|Mico-leão-dourado|Leontopithecus rosalia|Cordados|Mamíferos|Sim|Mata Atlântica, só no estado do Rio de Janeiro|Tem garras no lugar das unhas chatas dos outros macacos, com exceção do dedão do pé. Costuma ter gêmeos, criados pelo grupo todo.|Golden_lion_tamarin|
1|Urutau|Nyctibius griseus|Cordados|Aves|Sim|Quase toda a América do Sul e parte da América Central|A pálpebra tem duas ou três fendas sempre abertas: ele vigia o entorno de olhos fechados, imóvel como um galho.|Common_potoo|
1|Gralha-azul|Cyanocorax coeruleus|Cordados|Aves|Sim|Do sul de São Paulo ao Rio Grande do Sul|Come muito pinhão e tem papel importante em espalhar as sementes da araucária.|Azure_jay|Quase ameaçada
1|Kiwi-marrom|Apteryx mantelli|Cordados|Aves|Não|Ilha Norte da Nova Zelândia|O ovo está entre os maiores do mundo em relação ao tamanho do corpo da ave.|North_Island_brown_kiwi|
1|Camaleão-pantera|Furcifer pardalis|Cordados|Répteis|Não|Leste e norte de Madagascar|A língua pode ser mais comprida que o corpo inteiro. A fêmea com ovos escurece, sinal de que não quer acasalar.|Panther_chameleon|
1|Jararaca-ilhoa|Bothrops insularis|Cordados|Répteis|Sim|Só na Ilha da Queimada Grande, SP|Sem mamíferos para caçar na ilha, o veneno evoluiu para agir melhor em aves e animais de sangue frio.|Bothrops_insularis|
1|Sapinho-pingo-de-ouro|Brachycephalus ephippium|Cordados|Anfíbios|Sim|Mata Atlântica de ES, RJ, SP e MG|Não tem fase de girino: os ovos são postos em terra, e deles já saem sapinhos formados.|Brachycephalus_ephippium|Correção: esta espécie não ocorre no Paraná
1|Rã-de-vidro|Centrolenidae (família)|Cordados|Anfíbios|A definir|Florestas da América Central e do Sul|Quando dorme, esconde a maior parte do sangue no fígado e fica quase transparente.|Glass_frog|Escolher uma espécie: a fonte trata da família
1|Aruá-do-mato|Megalobulimus paranaguensis|Moluscos|Caracóis|Sim|Mata Atlântica, do sul de SP ao norte de SC, incluindo o Paraná|Passa cerca de 18 semanas por ano em dormência, a estivação, e concentra a postura de ovos logo antes dela.|https://scielo.br/j/isz/a/DCP6VWNSH7VGzdQknsmYtQL/?lang=en|Espécie definida agora: antes era só o gênero
2|Onça-pintada|Panthera onca|Cordados|Mamíferos|Sim|Do México ao norte da Argentina|Mata mamíferos mordendo através do crânio, entre as orelhas, e a mordida fura até casco de tartaruga.|Jaguar|Quase ameaçada
2|Morcego-vampiro|Desmodus rotundus|Cordados|Mamíferos|Sim|Américas|Sensores de calor no nariz acham vasos perto da pele. A saliva tem um anticoagulante chamado draculina.|Common_vampire_bat|
2|Harpia|Harpia harpyja|Cordados|Aves|Sim|Florestas tropicais das Américas|Tem as maiores garras entre as águias atuais e já foi vista levando presas de cerca de metade do próprio peso.|Harpy_eagle|
2|Sucuri-verde|Eunectes murinus|Cordados|Répteis|Sim|Norte da América do Sul|Olhos e narinas ficam no alto da cabeça, para espreitar submersa. A fêmea é bem maior: média de 4,6 m, contra 3 m do macho.|Green_anaconda|
2|Rã-kambô|Phyllomedusa bicolor|Cordados|Anfíbios|Sim|Amazônia e parte do Cerrado do Maranhão|A pele produz peptídeos que servem de defesa química.|Phyllomedusa_bicolor|Substitui a perereca-macaco, que era um gênero com 16 espécies. Saiu do bioma 1
2|Rã-dourada-venenosa|Phyllobates terribilis|Cordados|Anfíbios|Não|Só na Colômbia|A batracotoxina trava abertos os canais de sódio dos nervos. O veneno parece vir da dieta: em cativeiro, ela o perde.|Golden_poison_frog|Ameaçada
3|Tamanduá-bandeira|Myrmecophaga tridactyla|Cordados|Mamíferos|Sim|América Central e do Sul|A língua se prende direto no osso do peito, estica 45 cm e entra e sai umas 160 vezes por minuto.|Giant_anteater|Vulnerável
3|Lobo-guará|Chrysocyon brachyurus|Cordados|Mamíferos|Sim|Cerrado e campos da América do Sul|Não é lobo nem raposa: é o único do seu gênero. Come fruta e espalha as sementes da lobeira.|Maned_wolf|Quase ameaçado
3|Elefante-africano-da-savana|Loxodonta africana|Cordados|Mamíferos|Não|África, ao sul do Saara|As rachaduras da pele retêm água e ajudam a resfriar o corpo. A gestação, de uns 22 meses, é a mais longa entre os mamíferos.|African_bush_elephant|Ameaçado
3|Girafa|Giraffa (gênero)|Cordados|Mamíferos|Não|Savanas da África|O coração gera cerca do dobro da pressão humana. Uma rede de vasos no pescoço amortece o sangue quando ela abaixa a cabeça.|Giraffe|Proposta recente divide a girafa em 4 espécies
3|Rato-toupeira-pelado|Heterocephalus glaber|Cordados|Mamíferos|Não|Chifre da África e Quênia|Vive em colônias com rainha e operários e quase não controla a temperatura do corpo, algo único entre mamíferos.|Naked_mole-rat|
3|Tucano-toco|Ramphastos toco|Cordados|Aves|Sim|Cerrado, Pantanal e matas de galeria|O bico é um radiador: ajustando o fluxo de sangue, solta normalmente de 30% a 60% do calor que o corpo perde.|Toco_toucan|
3|Beija-flor-tesoura|Eupetomena macroura|Cordados|Aves|Sim|Principalmente Cerrado e Caatinga|À noite pode entrar em torpor, baixando a temperatura do corpo, mesmo sem estar com falta de energia.|https://repositorio.unesp.br/bitstream/11449/35628/1/WOSA1997XQ30100020.pdf|
3|Avestruz|Struthio camelus|Cordados|Aves|Não|África|Tem só dois dedos em cada pé e os maiores olhos entre os vertebrados terrestres: 5 cm de diâmetro.|Common_ostrich|
3|Dragão-de-komodo|Varanus komodoensis|Cordados|Répteis|Não|Ilhas da Indonésia|A borda serrilhada dos dentes tem uma capa alaranjada, rica em ferro, que mantém o corte.|Komodo_dragon|Ameaçado. Bom encaixe na savana, mas é de ilha
4|Cão-da-pradaria|Cynomys ludovicianus|Cordados|Mamíferos|Não|Grandes Planícies da América do Norte|Não hiberna de verdade: no inverno entra em torpor à noite e, no outono e inverno, perde uns 20% do peso.|Black-tailed_prairie_dog|
4|Raposa-vermelha|Vulpes vulpes|Cordados|Mamíferos|Não|Hemisfério Norte e, levada por humanos, Austrália|Ao caçar na neve ou no capim alto, o bote parece dar mais certo quando ela se alinha ao campo magnético da Terra.|Red_fox|
4|Coruja-buraqueira|Athene cunicularia|Cordados|Aves|Sim|Campos abertos das Américas|Tem pernas longas para correr atrás da presa e costuma morar em tocas abandonadas por outros animais.|Burrowing_owl|
4|Cobra-liga|Thamnophis sirtalis|Cordados|Répteis|Não|América do Norte|Resiste à toxina do tritão que come, numa corrida armamentista evolutiva, e retém o veneno, ficando ela mesma tóxica.|Common_garter_snake|
4|Tuatara|Sphenodon punctatus|Cordados|Répteis|Não|Ilhas da Nova Zelândia|Não é lagarto: é o último de uma ordem inteira. O filhote tem um terceiro olho visível no alto da cabeça.|Tuatara|Bioma aproximado: vive em ilhas costeiras
5|Urso-polar|Ursus maritimus|Cordados|Mamíferos|Não|Ártico|A pele é preta e os pelos externos são ocos e transparentes. Só as fêmeas grávidas hibernam.|Polar_bear|
5|Raposa-do-ártico|Vulpes lagopus|Cordados|Mamíferos|Não|Tundra do Ártico|O corpo arredondado reduz a perda de calor. Os casais ficam juntos para criar os filhotes em tocas complexas.|Arctic_fox|
5|Coruja-das-neves|Bubo scandiacus|Cordados|Aves|Não|Tundra do Ártico|A plumagem isola quase tão bem quanto a de um pinguim-de-adélia, e até os dedos são cobertos de penas.|Snowy_owl|
5|Pinguim-imperador|Aptenodytes forsteri|Cordados|Aves|Não|Antártica|Os ossos maciços evitam danos pela pressão, e a hemoglobina funciona com pouco oxigênio em mergulhos de até 535 m.|Emperor_penguin|
5|Rã-da-floresta|Lithobates sylvaticus|Cordados|Anfíbios|Não|América do Norte, até além do Círculo Polar|Congela no inverno, sem batimento nem respiração. Ureia e glicose limitam o gelo e protegem as células.|Wood_frog|Nome em português é tradução descritiva
6|Feneco|Vulpes zerda|Cordados|Mamíferos|Não|Desertos do norte da África|As orelhas soltam calor e escutam presas debaixo da areia. Os rins também são adaptados à falta de água.|Fennec_fox|
6|Dromedário|Camelus dromedarius|Cordados|Mamíferos|Não|Regiões secas da África e da Ásia|Tolera perder mais de 30% da água do corpo. A corcova não guarda água: é gordura.|Dromedary|Quase não há selvagens há cerca de 2 mil anos: é domesticado
6|Diabo-espinhoso|Moloch horridus|Cordados|Répteis|Não|Austrália|Bebe pela pele: canais entre as escamas levam a água até a boca por capilaridade.|Thorny_devil|
7|Leopardo-das-neves|Panthera uncia|Cordados|Mamíferos|Não|Montanhas da Ásia Central e do Himalaia|Não consegue rugir, porque as pregas vocais são curtas. A cauda guarda gordura e serve de cobertor para o rosto.|Snow_leopard|Vulnerável
7|Pika-americana|Ochotona princeps|Cordados|Mamíferos|Não|Montanhas do oeste da América do Norte|É parente dos coelhos e faz montes de feno no verão para comer no inverno.|American_pika|
7|Marmota-dos-alpes|Marmota marmota|Cordados|Mamíferos|Não|Montanhas da Europa|Hiberna em grupo por até nove meses: o coração cai para 5 batimentos por minuto e a respiração, para 1 a 3.|Alpine_marmot|
7|Condor-dos-andes|Vultur gryphus|Cordados|Aves|Não|Andes e costa oeste da América do Sul|Quase não bate asas: sobe em correntes de ar quente. Sem um esterno grande, o corpo é feito para planar.|Andean_condor|
8|Boto-cor-de-rosa|Inia geoffrensis|Cordados|Mamíferos|Sim|Bacias do Amazonas, Orinoco e alto Madeira|As vértebras não fundidas dão manobra entre as árvores da floresta alagada. Os machos são os mais rosados.|Amazon_river_dolphin|
8|Ornitorrinco|Ornithorhynchus anatinus|Cordados|Mamíferos|Não|Leste da Austrália e Tasmânia|Caça de olhos, ouvidos e narinas fechados, sentindo a eletricidade das presas. O macho tem esporões venenosos.|Platypus|
8|Jacaré-do-pantanal|Caiman yacare|Cordados|Répteis|Sim|Brasil, Bolívia, Paraguai e Argentina|Dentes de baixo podem atravessar furos na maxila, daí o apelido jacaré-piranha. Quebra conchas de caramujos com a boca.|Yacare_caiman|
8|Axolote|Ambystoma mexicanum|Cordados|Anfíbios|Não|Xochimilco, na região da Cidade do México|Chega à idade adulta sem sofrer metamorfose, com brânquias externas, e regenera membros.|Axolotl|Criticamente ameaçado
8|Poraquê|Electrophorus voltai|Cordados|Peixes|Sim|América do Sul|É o gerador biológico mais forte conhecido: descargas de até 860 volts.|Electrophorus_voltai|
8|Pirarucu|Arapaima gigas|Cordados|Peixes|Sim|Bacia do Amazonas|Precisa subir para respirar: a bexiga natatória é cheia de vasos e funciona como pulmão.|Arapaima|
8|Piramboia|Lepidosiren paradoxa|Cordados|Peixes|Sim|Pântanos do Amazonas, Paraguai e baixo Paraná|É um peixe pulmonado e depende do ar para respirar. O nome tupi quer dizer peixe-cobra.|South_American_lungfish|
8|Lampreia-marinha|Petromyzon marinus|Cordados|Peixes sem mandíbula|Não|Atlântico Norte e Grandes Lagos|No início do desenvolvimento, descarta cerca de 20% do DNA das células do corpo.|Sea_lamprey|Vive no mar ou em lagos e sobe os rios para se reproduzir
8|Hidra|Hydra (gênero)|Cnidários|Hidrozoários|A definir|Água doce, em regiões temperadas e tropicais|Regenera o corpo cortado e não parece envelhecer.|Hydra_(genus)|Gênero, não uma espécie
9|Ascídia|Ciona intestinalis|Cordados|Tunicados|A definir|Costas do mundo todo|O adulto parece um tubo mole, mas a larva é um girino parecido com um vertebrado. Lineu achou que era um molusco.|Ciona_intestinalis|Espécie espalhada por navios: falta confirmar o Brasil
9|Anfioxo|Branchiostoma floridae|Cordados|Cefalocordados|Não|Flórida (pelo nome: anfioxo-da-flórida)|O genoma dele mostrou que nosso parente mais próximo não é ele, mas a ascídia, que parece bem mais simples.|Branchiostoma_floridae|Falta confirmar a distribuição completa
9|Vieira-pata-de-leão|Nodipecten nodosus|Moluscos|Bivalves|Sim|Atlântico, da América do Norte ao Brasil|As vieiras têm até 200 olhos na borda do manto, e cada um forma a imagem com um espelho de cristais de guanina.|Scallop|A curiosidade vale para vieiras em geral
9|Polvo-das-ilhas|Octopus insularis|Moluscos|Cefalópodes|Sim|Brasil e Golfo do México|Só foi separado do polvo-comum em 2008. Faz caçadas curtas e intensas, camuflado, para se expor menos.|https://repositorio.furg.br/handle/1/3150?show=full|Nome em português é tradução descritiva
9|Lesma-do-mar-folha|Elysia chlorotica|Moluscos|Lesmas-do-mar|Não|Costa leste da América do Norte|Guarda dentro das células os cloroplastos das algas que come, por isso é chamada de lesma solar.|Elysia_chlorotica|Local a conferir. Nome em português é descritivo
9|Coral-cérebro-da-bahia|Mussismilia braziliensis|Cnidários|Corais|Sim|Só na Bahia e no Espírito Santo|É o principal construtor dos recifes de Abrolhos e forma colônias que passam de 1 m.|https://pt.wikipedia.org/wiki/Mussismilia_braziliensis|Vulnerável, segundo o ICMBio
9|Coral-de-fogo|Millepora alcicornis|Cnidários|Hidrozoários|Sim|Atlântico tropical, até o Brasil|Não é um coral verdadeiro: é mais próximo das águas-vivas e chega a soltar pequenas medusas.|Millepora_alcicornis|
9|Anêmona-do-mar brasileira|Bunodosoma caissarum|Cnidários|Anêmonas|Sim|Só na costa brasileira, incluindo Guaratuba, no Paraná|Vive entre a maré alta e a baixa, onde precisa evitar secar, e serve de abrigo para outros pequenos animais.|https://periodicos.pucpr.br/estudosdebiologia/article/download/22951/22049/40461|Nome em português é descritivo
9|Coral-vermelho|Corallium rubrum|Cnidários|Corais|Não|Principalmente no Mediterrâneo|O esqueleto é feito de espículas de carbonato de cálcio, e o vermelho vem de carotenoides.|Precious_coral|
9|Bolacha-do-mar|Encope emarginata|Equinodermos|Ouriços e bolachas|Sim|Do Caribe à Argentina|Sobre a simetria de cinco partes, a evolução devolveu frente e trás às bolachas-do-mar. As fendas ajudam a não ser levada pelas ondas.|Sand_dollar|A curiosidade vale para bolachas em geral
9|Estrela-do-mar-almofada|Oreaster reticulatus|Equinodermos|Estrelas|Sim|Atlântico oeste e Caribe, incluindo o Brasil|Junta um montinho de areia, vira o estômago para fora e digere o que houver ali.|Oreaster_reticulatus|Vulnerável no Brasil
9|Ouriço-pindá|Echinometra lucunter|Equinodermos|Ouriços e bolachas|Sim|Do Caribe ao Brasil|Escava a própria toca na rocha com os cinco dentes e sai à noite para comer algas.|https://animaldiversity.org/accounts/Echinometra_lucunter|Também chamado de pinaúna
9|Estrela-girassol|Pycnopodia helianthoides|Equinodermos|Estrelas|Não|Nordeste do Pacífico|Tem de 16 a 24 braços, chega a 1 m e caça ouriços. A população despencou a partir de 2013.|Pycnopodia|Criticamente ameaçada
10|Celacanto|Latimeria chalumnae|Cordados|Peixes|Não|Oeste do oceano Índico|É mais próximo de nós e dos peixes pulmonados que dos peixes comuns. A ciência só o reconheceu em 1938.|West_Indian_Ocean_coelacanth|Criticamente ameaçado
10|Lula-gigante|Architeuthis dux|Moluscos|Cefalópodes|Não|Oceano profundo|Flutua graças ao cloreto de amônio no corpo, mais leve que a água do mar. O olho chega a 27 cm.|Giant_squid|Falta confirmar registros no Brasil
10|Lula-vampira|Vampyroteuthis infernalis|Moluscos|Cefalópodes|A definir|Mar profundo, em oceanos tropicais e temperados|Vive onde quase não há oxigênio. Apesar do nome, os parentes mais próximos são os polvos.|Vampire_squid|Falta confirmar registros no Brasil
10|Água-viva-imortal|Turritopsis dohrnii|Cnidários|Hidrozoários|A definir|Mares temperados e tropicais do mundo|Sob estresse, a medusa adulta volta a ser pólipo: células já especializadas mudam de tipo.|Turritopsis_dohrnii|Falta confirmar registros no Brasil
10|Estrela-cesto|Gorgonocephalus eucnemis|Equinodermos|Ofiuroides|Não|Pacífico Norte, Ártico e Atlântico Norte|Os braços se ramificam várias vezes e formam uma rede com ganchos e muco. Preso o alimento, o braço se enrola num nó.|https://www.mbari.org/animal/basket-star/|
10|Porco-do-mar|Scotoplanes globosa|Equinodermos|Pepinos-do-mar|A definir|Planícies abissais, a mais de 1.200 m|É um pepino-do-mar que anda no fundo com pés cheios de líquido e come o que cai da superfície.|Scotoplanes|A fonte trata do gênero. Falta confirmar o Brasil
""".strip().split("\n")
ROWS = []
for i, l in enumerate(R):
    p = l.split("|"); assert len(p) == 10, (len(p), l)
    p[0] = int(p[0]); p[8] = p[8] if p[8].startswith("http") else W + p[8]
    ROWS.append(p)
if __name__ == "__main__":
    from collections import Counter
    print(len(ROWS)); print(Counter(r[0] for r in ROWS)); print(Counter(r[3] for r in ROWS)); print(Counter(r[5] for r in ROWS)); print(len({r[2] for r in ROWS}), max(len(r[7]) for r in ROWS))
    print([r[1] for r in ROWS if r[5]=='A definir'])
