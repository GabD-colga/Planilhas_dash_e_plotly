#Bibliotecas
import math
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# Lê a planilha CSV contendo os dados de e-commerce
def carregar_e_tratar_dados(caminho_csv):
    df = pd.read_csv(caminho_csv)
    
    # Remove linhas totalmente vazias
    df = df.dropna(how='all')
    
    # Usa 'for' para tratar colunas de texto e evitar valores nulos ou espaços em branco
    for col_texto in ['Marca', 'Gênero']:
        if col_texto in df.columns:
            df[col_texto] = df[col_texto].fillna('Não Informado').astype(str).str.strip()
            df.loc[df[col_texto] == '', col_texto] = 'Não Informado'
            
    # Usa 'for' para converter colunas numéricas e garantir que não haja valores inválidos
    colunas_numericas = ['Nota', 'N_Avaliações', 'Desconto', 'Preço', 'Qtd_Vendidos_Cod']
    for col in colunas_numericas:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
    # Remove registros com valores nulos nas métricas principais para evitar erros na regressão e correlação
    df = df.dropna(subset=colunas_numericas)
    
    # Evita preços zerados ou negativos caso não façam sentido na distribuição
    df = df[df['Preço'] > 0]
    
    

    return df

df = carregar_e_tratar_dados('data/raw/ecommerce_estatistica.csv')

#define valores minimos e máximos para o filtro de faixa de preço
preco_min = math.floor(df['Preço'].min())
preco_max = math.ceil(df['Preço'].max())

# Inicializa a aplicação Dash
app = Dash(__name__)

# Cria a lista de gêneros para ser usada no filtro do dropdown
opcoes_genero = [{'label': 'Todos', 'value': 'Todos'}] + [
    {'label': g, 'value': g} for g in sorted(df['Gênero'].unique())
]

# Layout da aplicação
app.layout = html.Div(children=[
    html.Header(style={
        #custmoização do cabeçalho
        'backgroundColor': '#7B2CBF',
        'color': 'white',
        'padding': '20px 30px',
        'textAlign': 'center',
        'boxShadow': '0 2px 6px rgba(0, 0, 0, 0.15)',
        'marginBottom': '30px'
    }, children=[
        html.H1("Dashboard de Análise de E-commerce", style={
            'margin': '0',
            'fontSize': '28px'
        })
    ]),
    # Corpo da aplicação
    html.Div(style={'padding': '0 25px 30px 25px'}, children=[
        html.Div(style={'width': '60%', 'margin': '0 auto 30px auto'}, children=[
            html.Label("Filtrar por Gênero:"),
            dcc.Dropdown(
                id='filtro-genero',
                options=opcoes_genero,
                value='Todos',
                clearable=False
            )
        ]),
        # Filtro de faixa de preço
        html.Div(style={'flex': '2'}, children=[
            html.Label("Filtrar por Faixa de Preço (R$):"),
            dcc.RangeSlider(
                id='filtro-preco',
                min=preco_min,
                max=preco_max,
                value=[preco_min, preco_max],
                marks={
                    preco_min: {'label': f'R$ {preco_min}', 'style': {'fontSize': '9px'}},
                    preco_max: {'label': f'R$ {preco_max}', 'style': {'fontSize': '9px'}}
                },
                tooltip={
                    "placement": "bottom",
                    "always_visible": True,
                    "style": {"fontSize": "12px", "padding": "3px 5px"}
                }
            )
        ]),
        # Espaçamento entre os filtros e os gráficos
        html.Div(style={'marginTop': '30px', 'marginBottom': '30px'}, children=[html.Hr()]),
        # Gráficos
        html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 3px 1fr', 'gap': '30px'}, children=[
            dcc.Graph(id='grafico-histograma'),
            html.Div(style={'backgroundColor': '#242424', 'height': '90%', 'width': '3px'}),
            dcc.Graph(id='grafico-dispersao')
        ]),

        html.Div(style={'marginTop': '30px', 'marginBottom': '30px'}, children=[html.Hr(style={
            'border': 'none', 'height': '3px', 'backgroundColor': '#242424'
        })]),

        html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 3px 1fr', 'gap': '30px'}, children=[
            dcc.Graph(id='grafico-barras'),
            html.Div(style={'backgroundColor': '#242424', 'height': '90%', 'width': '3px'}),
            dcc.Graph(id='grafico-pizza')
        ]),

        html.Div(style={'marginTop': '30px', 'marginBottom': '30px'}, children=[html.Hr(style={
            'border': 'none', 'height': '3px', 'backgroundColor': '#242424'
        })]),

        html.Div(style={'display': 'grid', 'gridTemplateColumns': '1fr 3px 1fr', 'gap': '30px'}, children=[
            dcc.Graph(id='grafico-densidade'),
            html.Div(style={'backgroundColor': '#242424', 'height': '90%', 'width': '3px'}),
            dcc.Graph(id='grafico-regressao')
        ]),

        html.Div(style={'marginTop': '30px', 'marginBottom': '30px'}, children=[html.Hr(style={
            'border': 'none', 'height': '3px', 'backgroundColor': '#242424'
        })]),

        html.Div(style={'marginTop': '30px'}, children=[
            dcc.Graph(id='grafico-calor')
        ])
    ])
])

# Callback reativo
@app.callback(
    [
        Output('grafico-histograma', 'figure'),
        Output('grafico-dispersao', 'figure'),
        Output('grafico-barras', 'figure'),
        Output('grafico-pizza', 'figure'),
        Output('grafico-densidade', 'figure'),
        Output('grafico-regressao', 'figure'),
        Output('grafico-calor', 'figure'),
    ],
    [Input('filtro-genero', 'value')],
     Input('filtro-preco', 'value')
)
# Função para atualizar os gráficos com base nos filtros selecionados
def atualizar_graficos(genero_selecionado, faixa_preco):
    if genero_selecionado == 'Todos':
        df_filtrado = df.copy()
    else:
        df_filtrado = df[df['Gênero'] == genero_selecionado]
    df_filtrado = df_filtrado[
        (df_filtrado['Preço'] >= faixa_preco[0]) & 
        (df_filtrado['Preço'] <= faixa_preco[1])
    ]
    # Garantia extra caso algum filtro resulte em DataFrame vazio
    if df_filtrado.empty:
        vazio = px.scatter(title="Nenhum produto encontrado nessa faixa de preço/gênero")
        return vazio, vazio, vazio, vazio, vazio, vazio, vazio


    # Histograma
    fig_hist = px.histogram(
        df_filtrado, x='Preço', nbins=20,
        title='Distribuição de Preços dos Produtos'
    ).update_layout(title_font_size=15,title_x=0.5)

    # Dispersão (nome e id padronizados com 's')
    fig_dispersao = px.scatter(
        df_filtrado, x='Preço', y='N_Avaliações', opacity=0.6,
        title='Relação entre Preço e Número de Avaliações'
    ).update_layout(title_font_size=14,title_x=0.5)

    # Top 10 Marcas
    g_marcas = df_filtrado.groupby('Marca')['Qtd_Vendidos_Cod'].sum().nlargest(10).reset_index()
    fig_bar = px.bar(
        g_marcas, x='Marca', y='Qtd_Vendidos_Cod', color='Marca',
        title='Top 10 Marcas por Volume de Vendas'
    ).update_layout(title_font_size=14,title_x=0.5)

    # Pizza de Gênero (agrupando < 3% em Outros)
    contagem = df['Gênero'].value_counts()
    percentuais = contagem / contagem.sum()
    principais = contagem[percentuais >= 0.03]
    outros_soma = contagem[percentuais < 0.03].sum()
    
    if outros_soma > 0:
        dados_pizza = pd.concat([principais, pd.Series({'Outros': outros_soma})]).reset_index()
    else:
        dados_pizza = principais.reset_index()
        
    dados_pizza.columns = ['Gênero', 'Quantidade']
    fig_pizza = px.pie(
        dados_pizza, names='Gênero', values='Quantidade', hole=0.3,
        title='Proporção de Produtos por Gênero (Geral)'
    ).update_layout(title_font_size=14)

    # Densidade
    fig_dens = px.violin(
        df_filtrado, x='Desconto', box=True, points=False,
        title='Densidade e Distribuição dos Descontos (%)'
    ).update_layout(title_font_size=14,title_x=0.5)

    # Regressão (só calcula linha de tendência se houver mais de 1 ponto válido)
    trend = 'ols' if len(df_filtrado) > 1 else None
    fig_reg = px.scatter(
        df_filtrado, x='Desconto', y='Qtd_Vendidos_Cod', trendline=trend, opacity=0.5,
        title='Regressão: Desconto vs Quantidade Vendida'
    ).update_layout(title_font_size=14,title_x=0.5)

    # Mapa de Calor
    colunas_corr = ['Nota', 'N_Avaliações', 'Desconto', 'Preço', 'Qtd_Vendidos_Cod']
    matriz_corr = df_filtrado[colunas_corr].corr().fillna(0).round(2)
    fig_calor = px.imshow(
        matriz_corr, text_auto=True, color_continuous_scale='RdBu_r',
        title='Mapa de Calor das Correlações'
    ).update_layout(title_font_size=14,title_x=0.5)
    # Retorna todos os gráficos
    return fig_hist, fig_dispersao, fig_bar, fig_pizza, fig_dens, fig_reg, fig_calor
# Executa a aplicação
if __name__ == '__main__':
    app.run(debug=True)
