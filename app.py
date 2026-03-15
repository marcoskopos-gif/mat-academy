import streamlit as st
from database import criar_tabela,carregar

criar_tabela()


imagem = st.image("C:\\Users\\MarcoOliveira\\OneDrive - RAIAR ORGANICOS S.A\\Python\\Plataforma de Exercícios\\logo_mat.png",width=150)

st.set_page_config(page_title="MAT Academy")

if "usuario" not in st.session_state:
    st.session_state.usuario = None

if st.session_state.usuario is None:

    from login import tela_login
    tela_login()

else:

    usuario = st.session_state.usuario

    dados = carregar(usuario)

    pontos = dados[0]
    fase = dados[1]

    st.title("MAT Academy")

    st.write("Aluno:", usuario)
    st.write("Pontuação:", pontos)

    st.subheader("Fases")

    if st.button("Fase 01"):
        st.switch_page("pages/fase_01.py")

    if fase >= 2:
        if st.button("Fase 02"):
            st.switch_page("pages/fase_02.py")
    else:
        st.write("🔒 Fase 02 bloqueada")

    if fase >= 3:
        if st.button("Fase 03"):
            st.switch_page("pages/fase_03.py")
    else:
        st.write("🔒 Fase 03 bloqueada")
