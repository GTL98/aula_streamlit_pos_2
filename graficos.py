# Importar as bibliotecas
import seaborn as sns
import streamlit as st
import plotly.express as px
import matplotlib.pyplot as plt
import plotly.figure_factory as ff


class Graficos:
    def __init__(self, df, coluna):
        self.df = df
        self.coluna = coluna

    def histograma_estatico(self):
        # Criar o hitograma
        fig, ax = plt.subplots()
        sns.histplot(
            data=self.df,
            x=self.coluna
        )

        # Título do gráfico e dos eixos
        ax.set_title(f'Histograma: {self.coluna}')
        ax.set_ylabel('Quantidade')

        fig.tight_layout()

        # Mostrar o gráfico
        st.pyplot(fig, width=1000)

    def boxplot_estatico(self):
        # Criar o boxplot
        fig, ax = plt.subplots()
        sns.boxplot(
            data=self.df,
            x=self.coluna
        )

        # Título do gráfico e do eixo
        ax.set_title(f'Boxplot: {self.coluna}')
        ax.set_ylabel(self.coluna)

        fig.tight_layout()

        # Mostrar o gráfico
        st.pyplot(fig, width=1000)

    def densidade_estatico(self):
        # Criar o gráfico de densidade
        fig, ax = plt.subplots()
        sns.histplot(
            data=self.df,
            x=self.coluna,
            kde=True,
            stat='count'
        )

        # Título do gráfico e do eixo
        ax.set_title(f'Gráfico de densidade: {self.coluna}')
        ax.set_ylabel('Quantidade')

        fig.tight_layout()

        # Mostrar o gráfico
        st.pyplot(fig, width=1000)

    def linha_estatico(self):
        # Criar o gráfico de linha
        fig, ax = plt.subplots()
        sns.lineplot(
            data=self.df,
            x=range(len(self.df[self.coluna])),
            y=self.coluna
        )

        # Título do gráfico e do eixo
        ax.set_title(f'Gráfico de linha: {self.coluna}')
        ax.set_ylabel('Produtos')

        fig.tight_layout()

        # Mostrar o gráfico
        st.pyplot(fig, width=1000)

    def pizza_estatico(self):
        # Saber a quantidade de cada item da tabela
        quantidade = self.df[self.coluna].value_counts()

        # Criar o gráfico de pizza
        fig, ax = plt.subplots()
        ax.pie(
            x=quantidade,
            labels=quantidade.index,
            autopct='%1.1f%%'
        )

        # Título do gráfico
        ax.set_title(f'Pizza: {self.coluna}')

        fig.tight_layout()

        # Mostrar o gráfico
        st.pyplot(fig, width=1000)

    def histograma_interativo(self):
        # Criar o histograma
        grafico = px.histogram(
            data_frame=self.df,
            x=self.coluna,
            title=f'Histograma: {self.coluna}'
        )

        # Mostrar o gráfico
        st.plotly_chart(grafico)

    def boxplot_interativo(self):
        # Criar o boxplot
        grafico = px.box(
            data_frame=self.df,
            x=self.coluna,
            title=f'Boxplot: {self.coluna}'
        )

        # Mostrar o gráfico
        st.plotly_chart(grafico)

    def linha_interativo(self):
        # Criar o gráfico de linha
        grafico = px.line(
            data_frame=self.df,
            y=self.coluna,
            hover_data='produto',
            title=f'Gráfico de linha: {self.coluna}'
        )

        # Mostrar o gráfico
        st.plotly_chart(grafico)

    def pizza_interativo(self):
        # Criar o gráfico de pizza
        grafico = px.pie(
            data_frame=self.df,
            names=self.coluna,
            title=f'Gráfico de linha: {self.coluna}'
        )

        # Mostrar o gráfico
        st.plotly_chart(grafico)