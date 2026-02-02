import streamlit as st
import requests
import pandas as pd
from datetime import datetime

# --- CONFIGURAÇÕES ---
# Lembre-se: no Docker usamos os nomes dos serviços!
API_BASE_URL = "http://backend:8000/api"
AUTH_URL = f"{API_BASE_URL}/token/"
AGENDAMENTOS_URL = f"{API_BASE_URL}/agendamentos/"
MEDICOS_URL = f"{API_BASE_URL}/medicos/"
PACIENTES_URL = f"{API_BASE_URL}/pacientes/"

st.set_page_config(page_title="ERP Hospitalar", page_icon="🏥", layout="wide")

# --- FUNÇÕES AUXILIARES ---
def get_auth_headers(token):
    return {"Authorization": f"Bearer {token}"}

# --- BARRA LATERAL (LOGIN & MENU) ---
st.sidebar.title("🔐 Login Seguro")

# Estado de Sessão
if "token" not in st.session_state:
    st.session_state["token"] = None

# Formulário de Login
if not st.session_state["token"]:
    usuario = st.sidebar.text_input("Usuário")
    senha = st.sidebar.text_input("Senha", type="password")
    if st.sidebar.button("Entrar"):
        try:
            response = requests.post(AUTH_URL, json={"username": usuario, "password": senha})
            if response.status_code == 200:
                st.session_state["token"] = response.json()["access"]
                st.sidebar.success("Login realizado! 🔓")
                st.rerun()
            else:
                st.sidebar.error("Credenciais inválidas.")
        except Exception as e:
            st.sidebar.error(f"Erro de conexão: {e}")
else:
    st.sidebar.success("Você está logado!")
    if st.sidebar.button("Sair"):
        st.session_state["token"] = None
        st.rerun()

# --- ÁREA PRINCIPAL ---
st.title("🏥 Sistema de Gestão Hospitalar")

if st.session_state["token"]:
    menu = st.sidebar.radio("Navegação", ["📊 Dashboard", "➕ Novo Agendamento"])
    headers = get_auth_headers(st.session_state['token'])

    # --- TELA 1: DASHBOARD ---
    if menu == "📊 Dashboard":
        st.subheader("Visualização de Consultas")
        try:
            response = requests.get(AGENDAMENTOS_URL, headers=headers)
            if response.status_code == 200:
                dados = response.json()
                if dados:
                    df = pd.DataFrame(dados)
                    tabela = df[['id', 'medico_nome', 'paciente_nome', 'data_horario', 'motivo']]
                    tabela.columns = ['ID', 'Médico', 'Paciente', 'Data/Hora', 'Motivo']
                    
                    col1, col2 = st.columns(2)
                    col1.metric("Total de Agendamentos", len(df))
                    
                    st.dataframe(tabela, use_container_width=True)
                else:
                    st.info("Nenhum agendamento encontrado.")
            else:
                st.error(f"Erro ao carregar dados: {response.status_code}")
        except Exception as e:
            st.error(f"Erro de conexão: {e}")

    # --- TELA 2: NOVO AGENDAMENTO ---
    elif menu == "➕ Novo Agendamento":
        st.subheader("Agendar Nova Consulta")
        
        with st.form("form_agendamento"):
            # Em um app real, buscaríamos a lista de médicos/pacientes da API para criar um selectbox
            # Aqui vamos usar IDs numéricos para simplificar, mas você pode evoluir isso!
            col_a, col_b = st.columns(2)
            medico_id = col_a.number_input("ID do Médico", min_value=1, step=1)
            paciente_id = col_b.number_input("ID do Paciente", min_value=1, step=1)
            
            data = st.date_input("Data da Consulta")
            hora = st.time_input("Hora da Consulta")
            motivo = st.text_area("Motivo da Consulta")
            
            submit = st.form_submit_button("📅 Agendar Consulta")

            if submit:
                # Formatar data para ISO 8601 que o Django aceita
                data_completa = datetime.combine(data, hora).isoformat()
                
                payload = {
                    "medico": medico_id,
                    "paciente": paciente_id,
                    "data_horario": data_completa,
                    "motivo": motivo
                }
                
                try:
                    res = requests.post(AGENDAMENTOS_URL, headers=headers, json=payload)
                    if res.status_code == 201:
                        st.success("Agendamento criado com sucesso! O e-mail foi disparado. 📧")
                    else:
                        st.error(f"Erro ao criar: {res.text}")
                except Exception as e:
                    st.error(f"Erro de conexão: {e}")

else:
    st.warning("👈 Por favor, faça login na barra lateral.")