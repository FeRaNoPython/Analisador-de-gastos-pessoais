# os comentários estão aqui pra eu registrar o que for difícil de aprender
import pandas as pd

df = pd.read_csv("gastos.csv", parse_dates=["data"]) # lê o CSV e transforma a coluna datas em datas de verdade e guarda na variável df

grupos_categorias = df.groupby("categoria")["valor"] # agrupa por categorias, tendo o "valor" como o valor dos grupos
grupos_categorias_totais_decrescente = grupos_categorias.sum().sort_values(ascending=False) # pega os totais de cada categoria na ordem decrescente

grupos_datas = df.groupby(df["data"].dt.to_period("M"))["valor"] # df["data"].dt.to_period("M") faz a ordenação por mês

grupos_datas_totais = grupos_datas.sum() # soma os totais das datas

idx_data_maior_valor = grupos_datas_totais.idxmax() # pega o ano e mês que mais gastou

valor_data_maior_valor = grupos_datas_totais.loc[idx_data_maior_valor]


ano_mes = str(idx_data_maior_valor).split("-") # separa o ano do mês no texto

mes = int(ano_mes[1]) # o mês fica numa variável pra aparecer num texto depois

grupos_categorias_totais_crescente = grupos_categorias.sum().sort_values() # guarda os totais das categorias na ordem crescente