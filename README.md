# 📑 DocuMind - Analisador Inteligente de PDFs com IA

<p align="center">
  <a href="https://docmindnickolas.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/🔴_ACESSAR_PROJETO_ONLINE-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Acessar Projeto Online">
  </a>
</p>

O **DocuMind** é uma aplicação web interativa desenvolvida em Python que transforma documentos PDF estáticos em uma base de conhecimento consultável. Utilizando a API do Google Gemini, o sistema extrai o texto do arquivo enviado pelo usuário e permite um bate-papo em tempo real, respondendo a perguntas estritamente com base no contexto do documento analisado.

---

## 🚀 Funcionalidades
* **Upload e Parsing Dinâmico:** Processamento em tempo real de arquivos binários (`.pdf`) e extração automatizada de texto página por página.
* **Consulta Contextualizada (IA Grounding):** Injeção do conteúdo extraído diretamente no prompt da Inteligência Artificial, limitando as respostas aos limites do documento e prevenindo alucinações de IA.
* **Interface Segura e Reativa:** Controle de fluxo na interface que condiciona a execução do modelo e das requisições apenas após a validação e verificação de integridade do arquivo.
* **Gestão de Segredos:** Proteção de credenciais de API utilizando variáveis de ambiente, seguindo os padrões de segurança corporativos.

## 🛠️ Tecnologias Utilizadas
| Tecnologia | Função |
| :--- | :--- |
| **Python** | Lógica de programação e backend |
| **Google Generative AI** | Consumo da API do modelo Gemini 2.5 Flash |
| **PyPDF** | Leitura, extração e parsing de texto em arquivos PDF |
| **Streamlit** | Construção da interface gráfica (UI) e upload de arquivos |
| **Dotenv** | Gerenciamento seguro de variáveis de ambiente (`.env`) |

## 💡 Competências Desenvolvidas
Este projeto demonstra domínio em **Engenharia de Prompts com Contexto** (conceito base para sistemas RAG - *Retrieval-Augmented Generation*), manipulação de dados não estruturados no Python e integração contínua de APIs de Grandes Modelos de Linguagem (LLMs) em aplicações web funcionais.