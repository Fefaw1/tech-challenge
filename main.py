import pandas as pd

# caminho do arquivo
file_path = 'data/olist_customers_dataset.csv'

# carregar dados
df = pd.read_csv(file_path)

# mostrar primeiras linhas
print(df.head())