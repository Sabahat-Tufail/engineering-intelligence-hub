import streamlit as st
from ask import ask

st.set_page_config(page_title="Engineering Intelligence Hub")
st.title("Engineering Intelligence Hub")
st.caption("Ask questions about my lecture notes. Every answer shows its sources.")

question = st.text_input("Your question")

if question:
    with st.spinner("Searching the notes..."):
        answer, sources = ask(question)

    st.markdown(answer)

    with st.expander("Show the retrieved chunks"):
        for s in sources:
            st.markdown(
                f"**{s['source']}, page {s['page']}** (distance {s['distance']:.2f})"
            )
            st.text(s["text"][:300])
