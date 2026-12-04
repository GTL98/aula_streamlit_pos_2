# Importar o Streamlit
import streamlit as st

# Configurações da página
st.set_page_config(
    page_title='Aula 03 - Página Inicial',
    page_icon=':rocket:',
    layout='wide'
)

# Título da página
st.title('Aula Pós 02')

# Descrição da página
st.subheader('Nesta aula veremos a criação de gráficos estáticos e interativos, seleção de múltiplas '
             'colunas para a criação desses gráficos e como colocar o site no ar (deploy) totalmente '
             'de graça!')
st.markdown('Objetivos:\n\n'
            '- Criação da classe de geração de gráficos\n\n'
            '- Criar gráficos estáticos\n\n'
            '- Criar gráficos interativos\n\n'
            '- Deploy do site')