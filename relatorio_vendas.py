import pandas as pd

# Baixar dataset de exemplo
url = "https://people.sc.fsu.edu/~jburkardt/data/csv/addresses.csv"
df = pd.read_csv(url)

# Simular ranking (contagem de sobrenomes)
ranking = df["last_name"].value_counts().reset_index()
ranking.columns = ["Sobrenome", "Ocorrências"]

# Salvar relatório
ranking.to_excel("relatorio_vendas.xlsx", index=False)
print("Relatório gerado!")