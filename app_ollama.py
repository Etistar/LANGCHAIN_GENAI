import os
from dotenv import load_dotenv
#from langchain_community.llms import Ollama
from langchain_ollama import OllamaLLM
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

##langsmith Tracking
os.environ['LANGSMITH_ENDPOINT'] = os.getenv('LANGSMITH_ENDPOINT')
os.environ['LANGSMITH_API_KEY'] = os.getenv('LANGSMITH_API_KEY')
os.environ['LANGSMITH_TRACING'] = "true"
os.environ["LANGSMITH_PROJECT"]=os.getenv("LANGSMITH_PROJECT")

## Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpfull assistant. Please respond to the question asked"),
        ("user","Question:{question}")
    ]
)

# streamlit framework
st.title("Langchain Demo with GPT-OSS")

input_text = st.text_input("What question do you have in mind?")

#Ollama GAMA 2 model 
#llm = Ollama(model = "gemma:2b")
llm = OllamaLLM(model="gemma:2b")

output_parser =StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))