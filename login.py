import streamlit as st
from database import criar_usuario

def tela_login():

    st.title("MAT Academy")

    st.write("Entre para iniciar os exercícios")

    usuario = st.text_input("Digite seu nome")

    if st.button("Entrar"):

        if usuario.strip() != "":

            criar_usuario(usuario)

            st.session_state.usuario = usuario

            st.success("Login realizado")

            st.rerun()

        else:

            st.warning("Digite um nome válido")