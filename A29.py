
import os
import streamlit as st

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Chatbot"
)

# App title
st.title("AI Chatbot")
st.write("Chat with OpenAI or Ollama models.")

# Select model
model_type = st.selectbox(
    "Choose your AI Model:",
    ["OpenAI", "Ollama"]
)

# User input
question = st.text_area(
    "Enter your question:",
    placeholder="Ask me anything..."
)

# Common prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer clearly and simply."),
    ("human", "{question}")
])

# Function to get answer
def get_answer(question, model_type):

    if model_type == "OpenAI":

        llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0.7
        )

    elif model_type == "Ollama":

        llm = ChatOllama(
            model="llama3.2:latest ",
            temperature=0.7
        )

    else:
        return "Invalid model selected."

    chain = prompt | llm

    response = chain.invoke({
        "question": question
    })

    return response.content


# Generate answer
if st.button("Generate Answer"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        try:
            with st.spinner("AI is thinking..."):

                answer = get_answer(
                    question,
                    model_type
                )

            st.subheader("AI Response")

            st.success(model_type + " Response")

            st.write(answer)

        except Exception as e:
            st.error(f"Error: {e}")
