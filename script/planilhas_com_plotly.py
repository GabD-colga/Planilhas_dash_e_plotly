#Bibliotecas utilizadas
import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px


# Lê a planilha CSV contendo os dados de e-commerce
df = pd.read_csv('data/raw/ecommerce_estatistica.csv') 

#Gráfico de histograma
def histograma(df):
    fig = px.histogram(
        df,
        x='Preço',
        nbins=20,
        title='Distribuição de Preços dos Produtos',
        color_discrete_sequence=['skyblue']
    )
    fig.update_layout(xaxis_title='Preço (R$)', yaxis_title='Frequência')
    return fig

#Gráfico de dispersão
def dispercao(df):
    fig = px.scatter(
        df,
        x='Preço',
        y='N_Avaliações',
        title='Relação entre Preço e Número de Avaliações',
        opacity=0.6
    )
    fig.update_layout(xaxis_title='Preço (R$)', yaxis_title='Número de Avaliações')
    return fig
#Gráfico de mapa de calor
def calor(df, colunas_corr=['Nota', 'N_Avaliações', 'Desconto', 'Preço', 'Qtd_Vendidos_Cod']):
    matriz_corr = df[colunas_corr].corr()
    fig = px.imshow(
        matriz_corr,
        text_auto=True,
        color_continuous_scale='RdBu_r',
        title='Mapa de Calor das Correlações'
    )
    return fig

#Gráfico de barras para as top 10 marcas
def top_marcas(df, n=10):
    G_marcas = df.groupby('Marca')['Qtd_Vendidos_Cod'].sum().nlargest(n).reset_index()

    fig = px.bar(
        G_marcas,
        x='Marca',
        y='Qtd_Vendidos_Cod',
        color='Marca',
        title=f'Top {n} Marcas por Volume de Vendas',
        color_discrete_sequence=px.colors.sequential.Viridis
    )
    fig.update_layout(xaxis_title='Marca', yaxis_title='Quantidade Vendida (Cód.)')
    return fig

#Gráfico de pizza da coluna gênero
def pizza_genero(df):
    contagem = df['Gênero'].value_counts()
    percentuais = contagem / contagem.sum()

    principais = contagem[percentuais >= 0.03]
    soma_outros = contagem[percentuais < 0.03].sum()

    if soma_outros > 0:
        outros = pd.Series({'Outros': soma_outros})
        dados_pizza = pd.concat([principais, outros])
    else:
        dados_pizza = principais

    fig = px.pie(
        values=dados_pizza.values,
        names=dados_pizza.index,
        title='Proporção de Produtos por Gênero',
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    return fig

#Gráfico de densidade
def densidade(df):
    fig = px.histogram(
        df,
        x='Desconto',
        histnorm='probability density',
        marginal='violin',
        title='Densidade dos Percentuais de Desconto',
        color_discrete_sequence=['purple']
    )
    fig.update_layout(xaxis_title='Desconto (%)', yaxis_title='Densidade')
    return fig

#Gráfico de Regressão
def regressao(df):
    fig=px.scatter(
        df,
        x='Desconto',
        y='Qtd_Vendidos_Cod',
        trendline='ols',
        title='Regressão: Desconto vs Quantidade Vendida',
        color_discrete_sequence=['red']
    )
    fig.update_layout(xaxis_title='Desconto (%)', yaxis_title='Quantidade Vendida (Cód.)')
    return fig

#Cria o aplicativo Dash
app = Dash(__name__)

#Define o layout do aplicativo com os gráficos
app.layout = html.Div([
    html.H1('Dashboard de Análise de Produtos', style={'textAlign': 'center'}),
    
    dcc.Graph(figure=histograma(df)),
    dcc.Graph(figure=dispercao(df)),
    dcc.Graph(figure=calor(df)),
    dcc.Graph(figure=pizza_genero(df)),
    dcc.Graph(figure=top_marcas(df)),
    dcc.Graph(figure=densidade(df)),
    dcc.Graph(figure=regressao(df))
])

#Gera o link para acessar o dashboard no navegador
if __name__ == '__main__':
    app.run(debug=True)