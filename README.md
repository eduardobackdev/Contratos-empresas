# 📊 Dashboard de Contratos

Este projeto é um dashboard interativo desenvolvido com Streamlit para visualização de contratos da empresa ao longo do tempo. Ele permite explorar dados de forma simples e dinâmica, facilitando a análise por período.



## 🚀 Funcionalidades

- Visualização de contratos em formato de gráfico de área
- Filtro por período:
  - Últimos 7 dias
  - Últimos 15 dias
  - Últimos 30 dias
- Carregamento eficiente de dados com cache
- Link direto para mais informações sobre contratos no portal oficial

---

## 🛠️ Tecnologias Utilizadas

- Streamlit — criação do dashboard interativo  
- Pandas — manipulação de dados  
- CSV — armazenamento dos dados  

---

## 📂 Estrutura do Projeto



📁 projeto/
│-- app.py
│-- resultados.csv
│-- README.md





## 📥 Como Executar o Projeto

1. Clone este repositório:

```bash
git clone https://github.com/eduardobackdev/Contratos-empresas
````

2. Acesse a pasta do projeto:

```bash
cd  Contratos-empresas
```

3. Instale as dependências:

```bash
pip install streamlit pandas
```

4. Execute a aplicação:

```bash
streamlit run app.py
```

---

## 📊 Sobre os Dados

O arquivo `resultados.csv` deve conter, no mínimo, as seguintes colunas:

* `Data` → Datas dos registros
* `Contratos` → Quantidade de contratos

---

## 🔗 Fonte de Dados

Para mais detalhes sobre contratos públicos, acesse:
👉 [https://pncp.gov.br/app/contratos](https://pncp.gov.br/app/contratos)

---

## ⚙️ Como Funciona

* Os dados são carregados com cache usando `@st.cache_data`, melhorando a performance.
* O usuário seleciona o período desejado via `selectbox`.
* O sistema filtra os últimos *N dias* do dataset.
* Um gráfico de área é exibido mostrando a evolução dos contratos.
