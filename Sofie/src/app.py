import streamlit as st
from agente import responder

def main():
    # Nome do usuário (pode ser fixo ou vir de input/cadastro)
    nome_usuario = "Maria"

    # Título da aplicação
    st.title("SOFIE - Sistema de Organização Financeira Inclusiva e Educativa")

    # Saudação personalizada
    st.write(f"Olá {nome_usuario}, em que posso ajudá-la hoje?")

    # Campo de pergunta
    pergunta = st.text_input("Digite sua pergunta:")

    # Resposta da SOFIE
    if pergunta:
        resposta = responder(pergunta)
        st.subheader("Resposta da SOFIE")
        st.write(resposta)

if __name__ == "__main__":
    main()
