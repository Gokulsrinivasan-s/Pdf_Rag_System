import streamlit as st
from rag import create_vector_store, ask_question
from router import decide_mode
from mcp_tools import calculator, weather

st.set_page_config(page_title="RAG + MCP Chatbot", layout="wide")

st.title("📚 RAG + MCP Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

uploaded_files = st.file_uploader(
    "Upload PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

# SAFE INIT
if uploaded_files and "index" not in st.session_state:

    with st.spinner("Processing PDFs..."):
        index, chunks, sources = create_vector_store(uploaded_files)

        st.session_state.index = index
        st.session_state.chunks = chunks
        st.session_state.sources = sources

    st.success("PDFs Ready!")

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# CHAT INPUT
if uploaded_files and "index" in st.session_state:

    if prompt := st.chat_input("Ask something..."):

        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.write(prompt)

        # ROUTER
        mode = decide_mode(prompt)

        st.write("🔍 Mode:", mode)

        answer = ""
        sources = []

        # ---------------- RAG ----------------
        if mode == "rag":

            answer, sources = ask_question(
                prompt,
                st.session_state.index,
                st.session_state.chunks,
                st.session_state.sources
            )

        # ---------------- MCP ----------------
        elif mode == "mcp":

            if "calc" in prompt.lower():
                expr = prompt.lower().replace("calc", "")
                answer = calculator(expr)

            elif "weather" in prompt.lower():
                answer = weather("Chennai")

            else:
                answer = "MCP tool not matched"

        # ---------------- BOTH ----------------
        elif mode == "both":

            rag_answer, sources = ask_question(
                prompt,
                st.session_state.index,
                st.session_state.chunks,
                st.session_state.sources
            )

            mcp_answer = "MCP available (extend tools)"

            answer = f"{rag_answer}\n\n🧠 MCP: {mcp_answer}"

        # SAVE RESPONSE
        st.session_state.messages.append({"role": "assistant", "content": answer})

        with st.chat_message("assistant"):
            st.write(answer)

            if sources:
                st.write("### Sources")
                for s in set(sources):
                    st.write("📄", s)