from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage 

load_dotenv()

model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.9)

messages = [
    SystemMessage(content="you r a funny AI agent")  
      
]

while True:
    print("-------------------- welcome type 0 to exit the application-----------")
    prompt = input("You : ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot :", response.content)
print(messages)
