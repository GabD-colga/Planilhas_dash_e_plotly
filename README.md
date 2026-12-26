# ATIVIDADES 22 E 23
# Planilhas, Dash e Plotly

Dashboard interativo em Python para visualizar e analisar dados de planilhas com Dash e Plotly.

## Recursos

- Importação e visualização de dados
- Gráficos interativos com Plotly
- Interface web construída com Dash
- Organização dos dados em tabelas e filtros

## Tecnologias

- Python
- Dash
- Plotly
- Pandas

## Pré-requisitos

- Python 3.9 ou superior

## Bibliotecas
- math
- pandas
- plotly
- matplotlib
- seaborn

## Instalação

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
```

## Como executar

```bash
python "planilhas_com_plotly(V2).py"
```

Depois, acesse `http://127.0.0.1:8050` no navegador.

## Estrutura sugerida

```text
Planilhas_dash_e_plotly/
├── script/
├── requirements.txt
├── data/
        raw/
            seu_arquivo.csv
└── README.md
```

## Separação dos scripts
 planilhas_com_dash.py -- Adaptação da atividade original que fiz com google notebook;

 planilhas_com_plotly.py -- Primeira versão da atividade, na qual tinha como ojetivo usar as funções basicas do plotly;

 planilhas_com_plotly(V2).py -- Segunda versão da atividade, revisei o projeto e tentei utilizar mais das funções HTML básicas, também utilizei callbacks e comecei a entender melhor suas interações, utilizei filtros por gênero e preço para aprender melhor a filtrar, realizei revisão no tratamento dos dados, processo no qual deixei a desejar anteriormente;

## NOTAS PARA APRIMORAR E ERROS
-- Praticar mais as interações entre os callbacks e interações do dcc, para melhor aplicação futura;
-- Estudar melhor o uso das carácteristicas do html e css e sua aplicação dentro das interações permitidas no dash;
-- Em alguns momentos a página não atualizava após edição no código, sendo necessário usar exit() no terminal e rodar o código novamente;
-- Não consegui pensar em uma maneira melhor para divisão dos gráficos em colunas, tentei fazer com que a linha vertical trespassasse as horizontais, porém sem sucesso;