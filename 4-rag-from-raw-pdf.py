from dotenv import load_dotenv
from os import getenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from pypdf import PdfReader

load_dotenv()
llm=ChatGroq(model=getenv("MODEL_NAME"),api_key=getenv("GROQ_API_KEY"))


reader=PdfReader("profile-of-ruthran-raghavan-chief-ai-scientist-here-and-now-ai.pdf")
pdf_text="\n".join([page.extract_text() for page in reader.pages])

history=[SystemMessage(content=f"you are a helpfull assistant. Answer questions only from the following document:\n\n{pdf_text}")]
print("Caremel AI with RAG Capabilities ! Type quit to exit.\n")
while True:
    user_input = input ("You:")
    if user_input.lower() == "quit":
        print("GoodBye!")
        break
    history .append(HumanMessage(content=user_input))
    response=llm.invoke(history)
    history.append(response)
    print(f"Caremel AI: {response}\n")