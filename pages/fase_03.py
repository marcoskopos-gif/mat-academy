import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from exercicios import executar_fase
from database import atualizar

# proteção login
if "usuario" not in st.session_state or st.session_state.usuario is None:
    st.error("Faça login primeiro")
    st.switch_page("app.py")

st.title("Fase 03 - Funções de Busca")

pontos, total = executar_fase("fase_03")

if pontos == total:

    st.success("Fase concluída 🎉")

    usuario = st.session_state.usuario

    atualizar(usuario, 30, 4)

    if st.button("Voltar ao menu"):
        st.switch_page("app.py")