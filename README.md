# Analisador de Gastos Pessoais
O programa lê um CSV, exibe as categorias e seus gastos totais em ordem decrescente e o mês com maior gasto e seu valor total, cria um gráfico de barras com as categorias e totais.
## Como o gráfico deve se parecer
O gráfico abre em uma janela separada e fica salvo como uma imagem chamada "grafico_categorias.png" na pasta do programa

![Gráfico das categorias e seus totais](grafico_categorias.png)

## Como deve se parecer a saída no terminal
```
Seus gastos totais em cada categoria do mais caro ao mais barato

Moradia: R$ 3578.30
Alimentação: R$ 1403.35
Educação: R$ 859.90
Transporte: R$ 552.10
Saúde: R$ 468.60
Lazer: R$ 305.60

O mês que você mais gastou foi Setembro, no total R$ 3244.70
```

## Tecnologias usadas
Python 3.15.2 e as bibliotecas Pandas e matplotlib no módulo pyplot.

## Formato do CSV
- O programa exige que o CSV com o nome "gastos.csv" respeite o formato: data (no formato "ano-mês-dia"); descricao (o que é o gasto); categoria; valor.
- O CSV é um arquivo de texto, então, como texto ele deve estar formatado da seguinte forma:
    - cabeçalho na primeira linha: "data,descricao,categoria,valor"
    - cada coluna deve estar separada por vírgula e deve estar grudada (sem espaço entre a vírgula e o texto)
    - todos os valores com casas decimais devem usar ponto ao invés de vírgula
- (O CSV que está nos arquivos no repositório usa dados inventados).

## Sobre a versão
- A versão 3.15 do Python adiciona o `lazy import`, que importa um módulo apenas no momento em que o código o chama. 
- Caso não possa baixar essa versão, pode remover qualquer palavra "`lazy`" que haja no programa (nesse só existe um em grafico.py, na linha 2).

## Como baixar
- No repositório clique no botão verde "Code" e em "Download ZIP", coloque-o na pasta que quiser e extraia os arquivos de dentro do ZIP dentro de onde colocou.
- A pasta correta para a execução é a que tem um arquivo dentro chamado "main.py".

## Como rodar

### Antes de tudo
- Instale o Python no site oficial na web (https://www.python.org/downloads/), execute o instalador que foi baixado e na janela de instalação, marque "Add python.exe to PATH". Instale a "Latest version" (mais recente) ou pelo menos a 3.15.0, por causa do `lazy import` que foi lançado na versão 3.15.
- Faça um teste para ver se o Python foi baixado com `python --version` no CMD ou qualquer outro terminal.
- (Opcional) Caso queira usar dados reais no programa, substitua o arquivo "gastos.csv" que vem no repositório por outro com o mesmo nome e formato descrito acima.

### No terminal pelo CMD
- Vá na pasta do programa no computador.
- Na barra de endereço da pasta no Explorador de Arquivos, apague o caminho e digite "cmd" e aperte Enter para abrir o terminal.
- Instale pelo terminal as bibliotecas Pandas e matplotlib com `pip install pandas matplotlib` para baixar ambos de uma vez. Uma vez baixado, não precisa baixar novamente.
- Execute o "main.py" com `python main.py` no terminal. 

### No VSCode
- Instale no seu computador o VSCode na página oficial na web (https://code.visualstudio.com/download).
- Vá em Extensions, na lateral esquerda, um ícone de 3 quadrados e um losango e pesquise e instale a extensão oficial do Python no VSCode.
- No canto superior esquerdo, clique em File -> Open Folder -> selecione a pasta do programa (a que tem o main.py).
- No topo, um pouco à esquerda, clique em Terminal -> New Terminal e digite `pip install pandas matplotlib`. Uma vez baixado, não precisa baixar novamente 
- Clique no arquivo à esquerda "main.py" e depois no botão de play, no canto superior direito.

## O que cada arquivo faz
- "analise_tabela.py" lê o CSV e pega os dados para exibição.
- "grafico.py" gera o gráfico e salva como uma imagem PNG.
- "main.py" é o principal, o que deve ser executado de fato e o que faz todo o programa funcionar.
