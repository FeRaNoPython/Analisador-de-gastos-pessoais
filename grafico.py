# os comentários estão aqui pra eu registrar o que foi difícil de aprender
lazy import matplotlib.pyplot as plt
from analise_tabela import grupos_categorias_totais_crescente

for categoria, total in grupos_categorias_totais_crescente.items(): #.items() num Series (tipo dessa variável) cada grupo e o valor dele
    barra = plt.bar(categoria, total) # faz as barras do gráfico de barras com (nome, valor)
    plt.bar_label(barra, fmt="R$ %.2f") # exibe os valores em cima das barras

plt.title("Gastos totais por categoria") # título acima do gráfico de barras

plt.xlabel("Categoria") # título abaixo da linha horizontal com os valores/categorias (linha x)
plt.ylabel("Valor total (em R$)") # título em pé à esquerda da linha vertical à esquerda do gráfico com a escala dos valores numéricos

plt.tight_layout() # evita os textos de se apagarem entre si


plt.savefig("grafico_categorias.png") # salva o gráfico em um arquivo.png
plt.show() # abre uma janela mostrando o gráfico

plt.close() # tira o gráfico da memória