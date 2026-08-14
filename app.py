import streamlit as st

from src.agent import ask_agent


st.set_page_config(
    page_title="VTU Information AI Agent",
    page_icon="🎓",
    layout="centered"
)


st.title("🎓 VTU Information AI Agent")

st.write(
    "Your AI assistant for VTU information, engineering academics, "
    "examinations, SGPA and CGPA."
)


# -----------------------------
# Chat history
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# -----------------------------
# User input
# -----------------------------

question = st.chat_input(
    "Ask your VTU question..."
)


if question:

    # Show user message
    with st.chat_message("user"):
        st.markdown(question)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # Get agent response
    with st.chat_message("assistant"):

        with st.spinner("🤖 Thinking..."):

            try:

                answer = ask_agent(question)

                st.markdown(answer)

            except Exception as e:

                st.error(
                    f"Something went wrong:\n\n{e}"
                )

                answer = str(e)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.header("🎓 Capabilities")

    st.markdown(
        """
        🌐 **VTU Information**

        📅 **Academic Calendars**

        📚 **Engineering Syllabus**

        📝 **Examination Information**

        🧮 **SGPA Calculator**

        📊 **CGPA Calculator**

        🔎 **Current VTU Information**
        """
    )

    st.divider()

    st.caption(
        "Powered by Gemini + LangChain + Google Search"
    )