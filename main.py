import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns

# Configuração do estilo dos gráficos
sns.set(style="whitegrid")
plt.figure(figsize=(14, 8))

# Carregamento dos dados
df_taxa = pd.read_csv('taxa_desemprego.csv', sep=';')

# Converter a coluna 'taxa_desemprego' para float, substituindo vírgulas por pontos
df_taxa['taxa_desemprego'] = df_taxa['taxa_desemprego'].str.replace(',', '.').astype(float)

# Converter a coluna 'Data' para datetime e formatar para %Y/%m/%d
df_taxa['Data'] = pd.to_datetime(df_taxa['Data'], format='%Y-%m-%d')

# Configurar o formato do eixo x para exibir anos e meses
ax = plt.gca()
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3)) # Mostrar a cada 3 meses
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
plt.xticks(rotation=45)

# Visualização da taxa de desemprego ao longo do tempo
plt.plot(df_taxa['Data'], df_taxa['taxa_desemprego'], linewidth=2)
plt.axvline(pd.to_datetime('2020/03'), color='red',linestyle='--', label='Início da Pandemia COVID-19')
plt.title('Evolução da Taxa de Desemprego no Brasil (2015-2024)', fontsize=16)
plt.xlabel('Data')
plt.ylabel('Taxa de Desemprego (%)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig('taxa_desemprego.png', dpi=300)
plt.show()
