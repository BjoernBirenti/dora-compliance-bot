import streamlit as st
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains import RetrievalQAWithSourcesChain
from langchain.chat_models import ChatOpenAI

import os
os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]

# --- SETUP ---
st.set_page_config(page_title="DORA Compliance Bot", layout="wide")
st.title("💬 DORA Compliance Bot")

# Session State
if "qa_chain" not in st.session_state:
    st.session_state.qa_chain = None
    st.session_state.chat_history = []

# --- FILE UPLOAD ---
st.sidebar.header("📄 DORA-Dokument hochladen")
uploaded_file = st.sidebar.file_uploader("Lade ein DORA-Dokument (PDF) hoch", type=["pdf"])

if uploaded_file:
    with st.spinner("Verarbeite Dokument..."):
        loader = PyPDFLoader(uploaded_file)
        documents = loader.load()
        splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
        chunks = splitter.split_documents(documents)

        embeddings = OpenAIEmbeddings()
        vectordb = Chroma.from_documents(chunks, embeddings)

        retriever = vectordb.as_retriever()
        llm = ChatOpenAI(model_name="gpt-4")
        qa_chain = RetrievalQAWithSourcesChain.from_chain_type(llm=llm, retriever=retriever)
        st.session_state.qa_chain = qa_chain
        st.success("Dokument erfolgreich verarbeitet!")

# --- CHAT UI ---
if st.session_state.qa_chain:
    st.subheader("❓ Stelle deine Frage zu DORA")
    user_input = st.text_input("Frage eingeben:")

    if st.button("Antwort anzeigen") and user_input:
        with st.spinner("Suche nach Antwort..."):
            result = st.session_state.qa_chain({"question": user_input})
            answer = result["answer"]
            sources = result.get("sources", "")

            # Antwort speichern
            st.session_state.chat_history.append((user_input, answer, sources))

    # Chatverlauf anzeigen
    if st.session_state.chat_history:
        for idx, (q, a, s) in enumerate(reversed(st.session_state.chat_history)):
            st.markdown(f"**Frage {len(st.session_state.chat_history) - idx}:** {q}")
            st.markdown(f"**Antwort:** {a}")
            if s:
                st.markdown(f"📚 Quellen: {s}")

            # Feedback-Funktion
            col1, col2 = st.columns([1, 1])
            with col1:
                st.button(f"👍 Hilfreich", key=f"helpful_{idx}")
            with col2:
                st.button(f"👎 Unklar", key=f"unclear_{idx}")

else:
    st.info("Bitte lade zuerst ein DORA-Dokument hoch, um loszulegen.")
