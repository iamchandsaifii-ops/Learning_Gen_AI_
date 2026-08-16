from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model("google_genai:gemini-3.5-flash-lite", temperature=0.7, max_output_tokens=20)

response = model.invoke("Write a poem on AI")