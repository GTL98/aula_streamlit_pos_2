# Importar o Pandas
import pandas as pd
import streamlit as st


@st.cache_data(show_spinner='Processando arquivo...')
def carregar_arquivo(upload):
    # Verificar qual tipo de arquivo foi selecionado
    if '.csv' in upload.name:
        df = pd.read_csv(upload)
    if '.xlsx' in upload.name:
        df = pd.read_excel(upload)

    return df