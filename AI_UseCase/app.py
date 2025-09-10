import streamlit as st
import os
import json
from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.prompts import PromptTemplate
from models.llm import get_llm
from models.embeddings import get_embedding_model
from utils.rag_utils import get_text_chunks, get_vector_store, get_conversational_chain
from utils.web_search import get_web_search_tool
from utils.ui import get_theme_css

# --- Constants and Setup ---
CHAT_HISTORY_DIR = "chat_history"
if not os.path.exists(CHAT_HISTORY_DIR):
    os.makedirs(CHAT_HISTORY_DIR)

st.set_page_config(page_title="Chatbot", page_icon="✨", layout="wide")

# --- Helper Functions for Chat History ---
def get_chat_history():
    return sorted([f.replace(".json", "") for f in os.listdir(CHAT_HISTORY_DIR) if f.endswith(".json")], reverse=True)

def save_chat(chat_id, messages):
    with open(os.path.join(CHAT_HISTORY_DIR, f"{chat_id}.json"), "w") as f:
        json.dump(messages, f)

def load_chat(chat_id):
    with open(os.path.join(CHAT_HISTORY_DIR, f"{chat_id}.json"), "r") as f:
        return json.load(f)

# --- Session State Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_chat" not in st.session_state:
    st.session_state.current_chat = None
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

# --- UI Rendering ---
st.markdown(get_theme_css(st.session_state.theme), unsafe_allow_html=True)

with st.sidebar:
    if st.button("➕ New Chat"):
        st.session_state.messages = []
        st.session_state.current_chat = None
        st.rerun()

    st.header("Chat History")
    chat_history = get_chat_history()
    for chat in chat_history:
        if st.button(chat, key=f"chat_{chat}"):
            st.session_state.messages = load_chat(chat)
            st.session_state.current_chat = chat
            st.rerun()

    st.divider()
    st.header("Settings")
    llm_provider = st.selectbox("LLM Provider", ["openai", "groq", "google"])
    response_mode = st.radio("Response Mode", ["Concise", "Detailed"])
    uploaded_file = st.file_uploader("Upload a document for RAG", type=["txt", "pdf"])
    
    st.divider()
    if st.button("Toggle Theme"):
        st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
        st.rerun()

st.title("Chatbot")

# --- Chat Interface ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is up?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Thinking..."):
        llm = get_llm(llm_provider)
        embedding_model = get_embedding_model()
        response = ""

        if uploaded_file is not None:
            # RAG mode
            try:
                file_contents = ""
                if uploaded_file.type == "application/pdf":
                    import PyPDF2
                    pdf_reader = PyPDF2.PdfReader(uploaded_file)
                    for page in pdf_reader.pages:
                        file_contents += page.extract_text()
                else:
                    file_contents = uploaded_file.read().decode("utf-8")
                text_chunks = get_text_chunks(file_contents)
                vector_store = get_vector_store(text_chunks, embedding_model)
                chain = get_conversational_chain(vector_store, llm)
                
                if response_mode == "Concise":
                    prompt += " \n\nProvide a concise answer."
                else:
                    prompt += " \n\nProvide a detailed answer."

                result = chain({"query": prompt})
                response = result["result"]
            except Exception as e:
                response = f"Error processing file: {e}"
        else:
            # Web search mode
            try:
                web_search_tool = get_web_search_tool()
                tools = [web_search_tool]
                
                prompt_template = '''
                Answer the following questions as best you can. You have access to the following tools:

                {tools}

                Use the following format:

                Question: the input question you must answer
                Thought: you should always think about what to do
                Action: the action to take, should be one of [{tool_names}]
                Action Input: the input to the action
                Observation: the result of the action
                ... (this Thought/Action/Action Input/Observation can repeat N times)
                Thought: I now know the final answer
                Final Answer: the final answer to the original input question

                Begin!

                Question: {input}
                Thought:{agent_scratchpad}
                '''
                agent_prompt = PromptTemplate.from_template(prompt_template)
                agent = create_react_agent(llm, tools, agent_prompt)
                agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

                if response_mode == "Concise":
                    prompt += " \n\nProvide a concise answer."
                else:
                    prompt += " \n\nProvide a detailed answer."

                result = agent_executor.invoke({"input": prompt})
                response = result["output"]
            except Exception as e:
                response = f"Error with web search: {e}"

        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

    # --- Save Chat ---
    if st.session_state.current_chat:
        save_chat(st.session_state.current_chat, st.session_state.messages)
    else:
        new_chat_id = "".join(filter(str.isalnum, prompt))[:50]
        st.session_state.current_chat = new_chat_id
        save_chat(new_chat_id, st.session_state.messages)
        st.rerun()