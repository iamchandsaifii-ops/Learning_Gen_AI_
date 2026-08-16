from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V4-Flash-0731")

model = ChatHuggingFace(llm=llm)

response = model.invoke("How can i use the HuggingFace for learning Generative AI")

print(response.content)