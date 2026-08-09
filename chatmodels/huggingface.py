from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv

# Load API keys from .env
load_dotenv()

# Step 1: Initialize Hugging Face Endpoint with a supported serverless model
llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-Coder-32B-Instruct",
    task="text-generation"
)

# Step 2: Wrap into ChatHuggingFace
chat_model = ChatHuggingFace(llm=llm)

# Step 3: Invoke model and print output
result = chat_model.invoke("Write 2 lines about artificial intelligence.")
print(result.content)
