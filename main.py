import analise_tabela

print("\nSeus gastos totais em cada categoria do mais caro ao mais barato\n")
for categoria, total in analise_tabela.grupos_categorias_totais_decrescente.items():
    print(f"{categoria}: R$ {total:.2f}")

meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]

print(f"\nO mês que você mais gastou foi {meses[analise_tabela.mes - 1]}, no total R$ {analise_tabela.valor_data_maior_valor:.2f}")

import grafico