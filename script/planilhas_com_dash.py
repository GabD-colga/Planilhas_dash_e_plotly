#Bibliotecas utilizadas
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from dash import Dash, dcc, html, Input, Output


# Lê a planilha CSV contendo os dados de e-commerce
df = pd.read_csv('data/raw/ecommerce_estatistica.csv') 

#Gráfico de histograma
def histograma(df, coluna='Preço', titulo='Distribuição de Preços dos Produtos', xlabel='Preço (R$)', bins=20, cor='skyblue'):
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x=coluna, bins=bins, kde=False, color=cor)
    plt.title(titulo)
    plt.xlabel(xlabel)
    plt.ylabel('Frequência')
    plt.show()

#Gráfico de dispersão
def dispercao(df,coluna_x='Preço', coluna_y='N_Avaliações', titulo='Relação entre Preço e Número de Avaliações', xlabel='Preço (R$)', ylabel='Número de Avaliações'):
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x=coluna_x, y=coluna_y, alpha=0.6)
    plt.title(titulo)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
plt.show()

#Gráfico de mapa de calor
def calor(df, colunas_corr=['Nota', 'N_Avaliações', 'Desconto', 'Preço', 'Qtd_Vendidos_Cod']):
    matriz_corr = df[colunas_corr].corr()
    plt.figure(figsize=(10, 8))
    sns.heatmap(matriz_corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
    plt.title('Mapa de Calor das Correlações')
    plt.show()

#Gráfico de barras para as top 10 marcas
def top_marcas(df, n=10):
    G_marcas = df.groupby('Marca')['Qtd_Vendidos_Cod'].sum().nlargest(n).reset_index()

    plt.figure(figsize=(10, 5))
    sns.barplot(
        data=G_marcas,
        x='Marca',
        y='Qtd_Vendidos_Cod',
        hue='Marca',
        palette='viridis',
        legend=False
    ) #adicionei algumas informações para remover um aviso que aparecia nos primeiros testes
    plt.title(f'Top {n} Marcas por Volume de Vendas')
    plt.xlabel('Marca')
    plt.ylabel('Quantidade Vendida (Cód.)')
    plt.xticks(rotation=45)
    plt.show()

#Gráfico de pizza da coluna gênero
def pizza_genero(df):
   # Agrupei as categorias pequenas em 'outros', pois os nomes haviam ficado sobrepostos no primeiro teste
   # Agrupa categorias que representam menos de 3%
    contagem = df['Gênero'].value_counts()
    percentuais = contagem / contagem.sum()

    principais = contagem[percentuais >= 0.03]
    outros = pd.Series({'Outros': contagem[percentuais < 0.03].sum()})
    dados_pizza = pd.concat([principais, outros])

    # Cria o gráfico sem rótulos em volta (usando legenda lateral)
    plt.figure(figsize=(8, 6))
    fatias, textos, autotextos = plt.pie(
        dados_pizza,
        autopct='%1.1f%%',
        startangle=90,
        pctdistance=0.75,
        colors=sns.color_palette('pastel')
    )

    # Adiciona legenda organizada fora do gráfico
    plt.legend(
        fatias,
        dados_pizza.index,
        title='Gênero',
        loc='center left',
        bbox_to_anchor=(1, 0, 0.5, 1)
    )

    plt.title('Proporção de Produtos por Gênero', pad=20)
    plt.axis('equal')
    plt.tight_layout()
    plt.show()

#Gráfico de densidade
def densidade(df, coluna='Desconto', titulo='Densidade dos Percentuais de Desconto', xlabel='Desconto (%)'):
    plt.figure(figsize=(8, 5))
    sns.kdeplot(data=df, x=coluna, fill=True, color='purple')
    plt.title(titulo)
    plt.xlabel(xlabel)
    plt.ylabel('Densidade')
    plt.show()

#Gráfico de Regressão
def regressao(df):
    plt.figure(figsize=(8, 5))
    sns.regplot(data=df, x='Desconto', y='Qtd_Vendidos_Cod', scatter_kws={'alpha': 0.5}, line_kws={'color': 'red'})
    plt.title('Regressão: Desconto vs Quantidade Vendida')
    plt.xlabel('Desconto (%)')
    plt.ylabel('Quantidade Vendida (Cód.)')
    plt.show()
