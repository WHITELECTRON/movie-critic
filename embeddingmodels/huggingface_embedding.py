from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv

# Load API keys from .env
load_dotenv()

# Initialize Hugging Face Endpoint Embeddings
embedding = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)

texts = [
    "Hello this is Akarsh Vyas",
    "Hello your name is YouTube",
    "And you all are very beautiful"
]

vector = embedding.embed_documents(texts)

print(vector)
