# Importar o Streamlit
import streamlit as st

# Importar o módulo de carregar o arquivo
from carregar_arquivo import carregar_arquivo

# Importar o módulo de geração de gráficos
from graficos import Graficos

# Configurações da página
st.set_page_config(
    page_title='Aula 03 - Gráfico Estático',
    page_icon=':rocket:',
    layout='wide'
)

# Título da página
st.title('Gráfico Estático')
st.divider()

# Enviar o arquivo
upload = st.file_uploader(
    label='Enviar o arquivo:',
    type=['csv', 'xlsx']
)

# Carregar o arquivo
if upload is not None:
    df = carregar_arquivo(upload)

    # Selecionar o tipo de gráfico
    grafico = st.selectbox(
        label='Selecionar o gráfico',
        placeholder='Selecione o tipo de gráfico a ser analisado',
        options=sorted([
            'Histograma',
            'Boxplot',
            'Linha',
            'Densidade',
            'Pizza'
        ]),
        index=None
    )

    if grafico is not None:
        # Separar as colunas numéricas das categóricas
        if grafico in ('Histograma', 'Boxplot', 'Densidade', 'Linha'):
            colunas_df = [coluna for coluna in df.columns if df[coluna].dtype != 'str']
        elif grafico == 'Pizza':
            colunas_df = [coluna for coluna in df.columns if df[coluna].dtype == 'str']

        # Obter as colunas da tabela
        colunas = st.selectbox(
            label='Selecione a coluna:',
            placeholder='Selecione a coluna para a criação do gráfico',
            options=colunas_df,
            index=None
        )

        # Instanciar a classe
        graficos = Graficos(df, colunas)

        # Mostrar o gráfico selecionado
        if colunas is not None:
            if grafico == 'Histograma':
                graficos.histograma_estatico()

            if grafico == 'Boxplot':
                graficos.boxplot_estatico()

            if grafico == 'Densidade':
                graficos.densidade_estatico()

            if grafico == 'Linha':
                graficos.linha_estatico()

            if grafico == 'Pizza':
                graficos.pizza_estatico()