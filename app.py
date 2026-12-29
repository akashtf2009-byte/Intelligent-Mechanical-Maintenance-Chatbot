import streamlit as st
from src.pdf_loader import extract_pdf_text
from src.rag import build_index, answer_question

st.set_page_config(page_title="Mechanical Maintenance Assistant", page_icon="⚙️")
st.title("⚙️ Intelligent Mechanical Maintenance Chatbot")
st.caption("Ask questions about uploaded machine manuals. Always follow site safety procedures.")

if "index" not in st.session_state:
    st.session_state.index = None
if "chunks" not in st.session_state:
    st.session_state.chunks = []

uploaded = st.file_uploader("Upload a machine manual (PDF)", type=["pdf"])
if uploaded:
    with st.spinner("Reading manual and preparing searchable sections..."):
        text = extract_pdf_text(uploaded)
        if not text.strip():
            st.error("No selectable text was found. This PDF may be scanned; OCR is not included yet.")
        else:
            index, chunks = build_index(text)
            st.session_state.index = index
            st.session_state.chunks = chunks
            st.success(f"Manual processed: {len(chunks)} searchable sections created.")

question = st.text_input("Ask a question about the manual", placeholder="Example: What does the manual say about lubrication?")
if st.button("Ask", type="primary", disabled=st.session_state.index is None or not question.strip()):
    with st.spinner("Searching the manual..."):
        response, sources = answer_question(question, st.session_state.index, st.session_state.chunks)
    st.subheader("Answer")
    st.write(response)
    st.subheader("Relevant manual sections")
    for i, source in enumerate(sources, start=1):
        with st.expander(f"Source {i}"):
            st.write(source)

st.info("Safety: This tool only summarizes uploaded documentation. It cannot verify machine condition. Do not bypass guards, interlocks, or safety procedures; ask a qualified technician to inspect faults.")
