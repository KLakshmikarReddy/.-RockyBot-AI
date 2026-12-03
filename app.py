import streamlit as st

st.set_page_config(page_title="RockyBot AI", page_icon="🔎")
st.title("RockyBot AI — News Research")
st.caption("Starter interface: document-grounded RAG features are not implemented yet.")

article_text = st.text_area(
    "Paste article or research text",
    height=220,
    placeholder="Paste text here to begin a basic ingestion demo..."
)

question = st.text_input("Ask a question about the pasted text")

if st.button("Analyze"):
    if not article_text.strip():
        st.warning("Paste some source text first.")
    elif not question.strip():
        st.warning("Enter a question.")
    else:
        st.info(
            "Scaffold only: connect a chunking, embedding, vector-search, "
            "and LLM pipeline to generate a grounded answer."
        )
        st.write("Characters ingested:", len(article_text))
