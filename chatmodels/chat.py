from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model="llama-3.3-70b-versatile", temperature=1,max_tokens=20)

result = model.invoke("write 5 lines poem")
print(result.content)
