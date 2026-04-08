import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def get_model(model_name,api_key,temperature,max_tokens):
    return ChatGroq(
        model=model_name,
        groq_api_key=api_key,
        temperature=temperature,
        max_tokens=max_tokens
    )


prompt=ChatPromptTemplate.from_messages(
    messages=[
        ("system","You are an helpful Assistant. Answer users Queries in-depth."),
        ("human","Please answer my question: {question}")
    ]
)

with st.sidebar:
    st.header('Settings')
    st.text('Configure Your Model and Output')
    API_key=st.text_input(type='password',label='Enter Your API key..',placeholder='API Key')
    model=st.selectbox(label="Select Model",placeholder='Select Your Model',options=['qwen/qwen3-32b','groq/compound','llama-3.1-8b-instant','openai/gpt-oss-120b'])
    temperature=st.slider(label='Select Temperature',min_value=0.0,max_value=2.0,step=0.1)
    max_tokens=st.slider(label='Select Maximum Output Tokens',min_value=50,max_value=5000)
    
st.header('Simple Chatbot')
st.text('Configure Your model from the settings side panel and enter your query for response')

parser=StrOutputParser()


if API_key:
    user_input=st.chat_input(placeholder='Enter Your message')
    if user_input:
        model=get_model(model_name=model,api_key=API_key,temperature=temperature,max_tokens=max_tokens)
        chain=prompt | model | parser
        st.write_stream(chain.stream({
            'question':user_input
        }))
    else:
        st.write("Please Enter Your query")
else:
    st.write('Please Check Your API Key. Issue With Your APIKey')