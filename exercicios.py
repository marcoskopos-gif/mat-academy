import json
import streamlit as st

def carregar_perguntas(fase):

    with open("C:\\Users\\MarcoOliveira\\OneDrive - RAIAR ORGANICOS S.A\\Python\\Plataforma de Exercícios\\data\\perguntas.json","r",encoding="utf8") as f:
        dados = json.load(f)

    return dados[fase]


def executar_fase(fase):

    perguntas = carregar_perguntas(fase)

    if "pontos_fase" not in st.session_state:
        st.session_state.pontos_fase = 0

    total = len(perguntas)

    progresso = st.progress(st.session_state.pontos_fase/total)

    for i,p in enumerate(perguntas):

        st.subheader(p["pergunta"])

        resposta = st.text_input("Resposta",key=f"{fase}_{i}")

        if st.button("Verificar",key=f"btn_{fase}_{i}"):

            if resposta.strip().upper()==p["resposta"].upper():

                st.success("Correto 🎉")
                st.session_state.pontos_fase +=1

            else:
                st.error("Resposta incorreta")

    progresso.progress(st.session_state.pontos_fase/total)

    return st.session_state.pontos_fase,total