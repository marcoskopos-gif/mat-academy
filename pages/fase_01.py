import streamlit as st
import sys
import os

# permite importar arquivos da pasta principal
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from exercicios import executar_fase
from database import atualizar

# proteção de login
if "usuario" not in st.session_state or st.session_state.usuario is None:
    st.error("Faça login primeiro")
    st.switch_page("app.py")

st.title("Fase 01 - Excel Básico")

pontos, total = executar_fase("fase_01")

if pontos == total:

    st.success("Fase concluída 🎉")

    usuario = st.session_state.usuario

    atualizar(usuario, 10, 2)

    if st.button("Voltar ao menu"):
        st.switch_page("app.py")