import streamlit as st
from rag import ask_assistant
from rag import NO_INFO_MESSAGE

st.set_page_config(page_title="Personal Knowledge Assistant")
st.title("Personal Knowledge Assistant")
st.markdown("This is a personal AI assistant that answers questions based on your own provided notes.")

if "history" not in st.session_state:
    st.session_state.history = []

with st.form(key="question_form", clear_on_submit=True):
    user_question = st.text_input("What do you want to learn from your notes?")
    submitted = st.form_submit_button("Ask")

if submitted:
    if user_question.strip() == "":
        st.warning("Please enter a question!")
    else:
        with st.spinner("Searching the notes and generating an answer..."):
            try:
                answer, context = ask_assistant(user_question)
                st.session_state.history.append((user_question, answer, context))
            except Exception as e:
                st.error(f"An error occurred: {e}")

# display question history
for question, answer, context in reversed(st.session_state.history):
    st.success(f"Q: {question}")
    st.write(answer)
    if answer.strip() != NO_INFO_MESSAGE:
        with st.expander("🔍 View Source Citation"):
            st.info(context)