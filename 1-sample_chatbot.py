from dotenv import load_dotenv
from os import getenv
from langchain_groq import ChatGroq

load_dotenv()
llm=ChatGroq(model=getenv("MODEL_NAME"),api_key=getenv("GROQ_API_KEY"))

print("Here and Now AI's Chatbot ! Type quit to exit.\n")
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        print("Goodbye!")
        break
    response = llm.invoke(user_input)
    print(f"Caremel AI: {response}\n")