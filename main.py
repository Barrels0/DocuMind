import streamlit as st
import google.generativeai as gg
import os
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

st.set_page_config(page_title="DocuMind", layout="centered")

chave = os.getenv("API_KEY")
gg.configure(api_key=chave)

modelo = gg.GenerativeModel('gemini-2.5-flash')

st.title("📑 Analisador de Documentos PDF")
st.write("Faça o upload de um PDF e faça perguntas diretamente para a IA sobre o conteúdo dele.")
st.divider()

arquivo_submetido = st.file_uploader("Envie seu arquivo PDF aqui", type="pdf")

if arquivo_submetido is not None:
    
    leitor_pdf = PdfReader(arquivo_submetido)
    txt_pdf = ""
    for pagina in leitor_pdf.pages:
        txt_pdf += pagina.extract_text()
        
    st.success("PDF carregado e processado com sucesso!")
    
    pergunta = st.text_input("O que você deseja saber sobre este documento?")
    
    if st.button("Perguntar à IA", type="primary", use_container_width=True):
        if pergunta:
            with st.spinner("Analisando o documento e gerando resposta..."):
                prompt = f"""
                Você é um assistente de análise de documentos. 
                Use APENAS o texto abaixo para responder à pergunta do usuário. Se a resposta não estiver no texto, diga que não sabe.

                TEXTO DO DOCUMENTO:
                {txt_pdf}

                PERGUNTA DO USUÁRIO:
                {pergunta}
                """
                try:
                    resposta = modelo.generate_content(prompt)

                    st.divider()
                    st.subheader("💡 Resposta:")
                    st.markdown(resposta.text)

                except Exception as e:
                    st.error(f"Ocorreu um erro ao conectar com a IA: {e}")
        else:
            st.warning("Por favor, digite uma pergunta para a IA responder!")
else:
    st.info("👆 Para começar, faça o upload de um arquivo PDF acima.")