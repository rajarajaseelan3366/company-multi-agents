import streamlit as st

from router import route_question

from agents.it_agent import it_agent
from agents.hr_agent import hr_agent
from agents.admin_agent import admin_agent
from agents.accounts_agent import accounts_agent
from agents.telecalling_agent import telecalling_agent


# ==========================================
# Streamlit Page
# ==========================================

st.set_page_config(
    page_title="Company AI Assistant",
    page_icon="🤖"
)

st.title("🤖 Company AI Assistant")
st.write("Ask your question and I will route it to the right department.")


# ==========================================
# User Input
# ==========================================

question = st.text_input(
    "Enter your question:"
)


# ==========================================
# Ask Button
# ==========================================

if st.button("Ask AI"):

    if not question:
        st.warning("Please enter a question.")

    else:

        # Route the question
        department = route_question(question)

        st.info(f"📍 Routed to: {department}")


        # ==================================
        # Call the correct agent
        # ==================================

        if department == "IT":

            answer = it_agent(question)

        elif department == "HR":

            answer = hr_agent(question)

        elif department == "ADMIN":

            answer = admin_agent(question)

        elif department == "ACCOUNTS":

            answer = accounts_agent(question)

        elif department == "TELECALLING":

            answer = telecalling_agent(question)

        else:

            answer = (
                "Sorry, I couldn't identify "
                "the correct department."
            )


        # ==================================
        # Display Answer
        # ==================================

        st.subheader("🤖 Answer")

        st.write(answer)