import streamlit as st 
import os
from src.rag_chain import ask_question

st.set_page_config(page_title="Personal AI Agent",page_icon="🤖",layout="centered")
st.title("My personal AI Agent")
st.success("Docker environment is running")
st.write("Welcome to gemini powered Personal AI Agent")

if os.getenv("GOOGLE_API_KEY"):
    st.write("Gemini API key detected")
else:
    st.warning("Gemini API key not configured")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"]=="assistant":
            sources=msg.get("sources",[])
            if sources:
                with st.expander("View retrieved Sources"):
                    for src in sources:
                        file_name=os.path.basename(src["source"])
                        page=src.get("page")
                        if page is not None:
                            st.write(f"{file_name} - Page {page+1}")
                        else:
                            st.write(f"{file_name}")

question=st.chat_input("Ask something about yourself...")

if question:
    st.session_state.messages.append({
        "role":"user","content":question
    })
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking...."):
            try:
                result=ask_question(question)
                answer=result["answer"]
                sources=result["sources"]
                st.markdown(answer)

                if sources:
                    with st.expander("View retrived Sources"):
                        for src in sources:
                            file_name=os.path.basename(src["source"])
                            page=src.get("page")
                            if page is not None:
                                st.write(f"{file_name} - Page {page+1}")
                            else:
                                st.write(f"{file_name}")

                st.session_state.messages.append({
                    "role":"assistant","content":answer,"sources":sources
                })
            except Exception as error:
                error_msg=("Sorry something went wrong while processing you question")
                st.error(error_msg)
                st.exception(error)
                st.session_state.messages.append({
                    "role":"assistant","content":error_msg,"sources":[]
                })

if st.sidebar.button("Clear Chat History"):
    st.session_state.messages=[]
    st.rerun()

