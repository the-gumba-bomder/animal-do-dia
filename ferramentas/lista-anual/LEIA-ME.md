# Lista anual do Animal do dia

O widget mostra um animal por dia. A lista de 2027 está em `dados/animais/`. A de cada ano seguinte fica em `dados/<ano>/` e é preparada aos poucos, 8 animais por vez.

- `lista.json`: as fichas completas, na ordem dos dias, com fontes, autor e licença da foto.
- `00.json`, `01.json`...: os blocos que o widget lê. São gerados pelo programa; não edite à mão.

Se faltar um dia na lista do ano, o widget usa o animal de 2027 daquele dia.

## Como preparar um lote

Programa: `python3 -I ferramentas/lista-anual/adiciona.py` (sem argumentos, mostra a ajuda).

1. `situacao`: mostra o ano, quantos faltam e as silhuetas disponíveis. Se responder LISTA COMPLETA, pare: não há nada a fazer.
2. Escolha 8 espécies reais e variadas (mamíferos, aves, répteis, anfíbios, peixes, invertebrados), nos biomas menos usados, sem o mesmo bioma em dias seguidos. Só serve espécie com parente de corpo parecido entre as silhuetas. Confira com `existe "Nome" "Nome cientifico"`.
3. Pesquise cada espécie na web. Tamanho, onde vive e curiosidade precisam aparecer nas fontes lidas. Prefira zoológicos, museus, universidades e órgãos de fauna. Com fontes em conflito ou dado duvidoso, use outro dado ou troque de espécie. Nada de memória.
4. Procure a foto no Wikimedia Commons, pelo navegador:
   `https://commons.wikimedia.org/w/api.php?action=query&format=json&formatversion=2&generator=search&gsrnamespace=6&gsrlimit=4&gsrsearch=<Nome%20cientifico>%20filetype%3Abitmap&prop=imageinfo&iiprop=size%7Cmime%7Cextmetadata&iiextmetadatafilter=LicenseShortName%7CArtist`
   Licença CC0, CC BY, CC BY-SA ou domínio público. Copie nome, largura, altura, licença e autor da resposta, sem adivinhar.
5. Abra o endereço dado por `foto "ARQUIVO" LARGURA` e olhe a foto: o animal certo, vivo, inteiro ou bem reconhecível, nítido, sem texto nem moldura. Se não abrir ou não servir, escolha outra.
6. Escreva `novos.json` FORA do repositório, com 8 fichas no formato de `dados/2028/lista.json`.
   - Texto em português do Brasil, simples, sem travessão. Curiosidade de 50 a 134 letras, terminada em ponto. Nome até 31, "onde" até 66, "medida" até 17 (de comprimento, até o ombro, de altura, de asa a asa...).
   - `silhueta`: `de` é o nome científico do parente; `eixo` e `cm` dizem quanto o DESENHO inteiro mede. Se a medida for "até o ombro", multiplique a altura do desenho do parente por (ombro novo ÷ ombro do parente).
7. `junta /caminho/novos.json`: confere tudo e só grava se as 8 passarem. Corrija a ficha apontada e repita. Não mude o programa para fazer uma ficha passar.
8. `confere`. Depois, commit só de `dados/<ano>/` e push na `main`. Se o push for recusado porque a `main` andou, `git pull --rebase` e tente de novo. Nunca force o push.

Para corrigir uma ficha pronta: edite `lista.json` e rode `refaz <ano>`.

Não altere `dados/animais/`, `fundos/`, `widget/` nem fichas já prontas.
