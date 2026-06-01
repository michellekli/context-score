import streamlit as st
from src.contextscore.scoring import embed

st.set_page_config(page_title="ContextScore", layout="centered")
st.title("ContextScore")
st.markdown("Semantic relevance scoring for text.")

sample = ["hello world", "goodbye"]

if st.button("Test scoring module"):
    with st.spinner("Generating embeddings..."):
        result = embed(sample)
    st.success(f"Embedding shape: {result.shape}")
    st.write(result)