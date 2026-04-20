import streamlit as st
import pandas as pd

st.set_page_config(page_title= "Contratos Empresa")

with st.container():
    st.subheader("")   
    st.title("Dashboard de Contratos")
    st.write("Aqui você pode encontrar informações sobre os contratos da empresa.")
    st.write("Quer mais informações sobre um contrato? [Clique no botão abaixo!](https://pncp.gov.br/app/contratos)")


@st.cache_data
def carregar_dados():
    tabela = pd.read_csv("resultados.csv")
    return tabela


with st.container():
    st.write("---")
    st.subheader("Contratos em periodo de Anos")
    qtde_dias = st.selectbox("Selecione o período" , ["7D", "15D", "30D"])
    num_dias = int(qtde_dias.replace("D", ""))
    dados = carregar_dados()
    dados = dados [-num_dias :]

    st.area_chart(dados, x="Data", y="Contratos")


