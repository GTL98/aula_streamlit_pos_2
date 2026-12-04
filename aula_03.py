# Importar o Streamlit
import streamlit as st

# Páginas de navegação
pg = st.navigation(
    [
        st.Page('./pages/pagina_inicial.py', title='Página Inicial'),
        st.Page('./pages/grafico_estatico.py', title='Gráfico Estático'),
        st.Page('./pages/grafico_interativo.py', title='Gráfico Interativo')
    ]
)

pg.run()