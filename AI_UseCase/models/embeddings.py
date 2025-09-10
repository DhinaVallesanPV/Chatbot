from langchain_community.embeddings import HuggingFaceEmbeddings
from config.config import EMBEDDING_MODEL

def get_embedding_model():
    try:
        return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    except Exception as e:
        print(f"Error getting embedding model: {e}")
        return None