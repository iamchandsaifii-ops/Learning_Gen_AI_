from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


model = ChatMistralAI(
    model  = "mistral-small-2506", temperature = 0.7
)

print("choose you model style")
print("press 1 for flexseed style")
print("press 2 for funny style")
print("press 3 for angry style")
choice = input("Enter your style choice: ")

if choice == "1":
    mode = "You are a flexseed AI agent and reply in a flexseed style!"
elif choice == "2":
    mode = "You are a funny AI agent!"

elif choice == "3":
    mode = "You are an angry AI agent!"

messages = [
    SystemMessage(content=mode)
]

print("-----Welcome to the Mistral AI Chatbot!-----")

while True:

    prompt = input("You : ")
    messages.append(HumanMessage(content=prompt))

    if prompt == "0":
        break

    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print(response.content)
    print("Press 0 for stop the conversation.")

print(messages)