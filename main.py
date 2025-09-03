from legendador import legendar
import streamlit as st

def app():
    """
    Aplicativo Streamlit para gerar legendas automaticamente a partir de vídeos (.mp4)
    ou áudios (.mp3). O usuário pode fornecer um contexto para melhorar a precisão
    da transcrição.
    """
    
    st.header("Legendador", divider=True)
    st.markdown("#### Gere a legenda de qualquer vídeo ou áudio automaticamente")

    contexto = st.text_input("Dê algum contexto do que o vídeo se trata para ajudar na legenda")
    arquivo = st.file_uploader("Selecione o vídeo (.mp4) ou o áudio (.mp3) para legendar", type=["mp4", "mp3"])
    if arquivo:
        legenda = legendar(arquivo, contexto)
        st.write(f"Arquivo {arquivo.name} legendado com sucesso")
        st.write(legenda)

if __name__ == "__main__":
    app()
