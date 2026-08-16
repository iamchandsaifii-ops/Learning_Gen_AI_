from langchain_huggingface import HuggingFaceEmbeddings


embedding = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

texts = [
    "Hello I am chand How are you",
    "I am fine and you",
    "I am also good"
]

vector = embedding.embed_documents(texts)