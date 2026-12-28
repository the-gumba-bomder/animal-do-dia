# Proposta B: como o widget é montado
1. `geo3.py` tem a geometria das duas superfícies; `spec3.py`, o traçado dos elementos naturais e a raiz de cada um; `cut3.py` recorta e testa a continuidade; `atlas3.py` gera `fundos/camadas-b`.
2. `sil6.py` refaz as silhuetas, `fonte.py` extrai as letras da Figtree (em `fontes/figtree`, licença OFL) e `blob.py` comprime tudo sem perda.
3. `m6.py` junta `widget.tpl.js`, os dados e as imagens em `widget/widget.js`.
4. `previa/` executa o widget.js de verdade e desenha as prévias. São simulações, não capturas do celular.

Os caminhos dentro dos scripts são os da pasta de trabalho original.
Todos os 11 cenários têm primeiro plano na vertical. Na horizontal, Selva, Savana, Pradaria e Mar profundo ficam só com o vidro: nenhum elemento passava sem atrapalhar a leitura ou parecer solto.
A versão instalada lê `fundos/camadas-b` da branch main (montar com `RAMO=main`).
