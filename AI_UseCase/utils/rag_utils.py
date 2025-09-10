from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA

def get_text_chunks(text):
    try:
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = text_splitter.split_text(text)
        return chunks
    except Exception as e:
        print(f"Error getting text chunks: {e}")
        return None

def get_vector_store(text_chunks, embedding_model):
    try:
        vector_store = FAISS.from_texts(text_chunks, embedding=embedding_model)
        return vector_store
    except Exception as e:
        print(f"Error getting vector store: {e}")
        return None

def get_conversational_chain(vector_store, llm):
    try:
        chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=vector_store.as_retriever(),
            return_source_documents=True
        )
        return chain
    except Exception as e:
        print(f"Error getting conversational chain: {e}")
        return None