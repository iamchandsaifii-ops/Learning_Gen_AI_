# 🚀 Generative AI Learning Journey

Welcome to my Generative AI playground! This repository contains a collection of projects I've built while learning LangChain, Large Language Models (LLMs), and AI web app development. 

## 🛠️ Tech Stack
* **Frameworks:** LangChain, Streamlit
* **LLMs Used:** Mistral AI, Google Gemini, DeepSeek (HuggingFace), TinyLlama
* **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`)
* **Utilities:** Pydantic (for structured outputs), python-dotenv

## 📂 Key Projects & Scripts

### 1. Multi-Persona AI Chatbot (CLI & Web UI)
* **Description:** An interactive chatbot that lets the user choose the AI's personality (Flexseed, Funny, Angry). 
* **Highlights:** Started as a CLI tool and upgraded to a responsive web app using **Streamlit**. Implemented `st.session_state` to maintain chat history across user interactions.

### 2. Structured Information Extractor
* **Description:** An AI tool designed to analyze raw text and extract strictly formatted data.
* **Highlights:** Utilized `ChatPromptTemplate` and `PydanticOutputParser` to reliably extract entity data (e.g., Movie Titles, Cast, Ratings) into JSON-ready Python objects without hallucination.

### 3. Open-Source Model Experiments
* **Description:** A series of scripts testing various open-source models using HuggingFace.
* **Highlights:** Successfully implemented both API-based inference (`HuggingFaceEndpoint`) and local execution (`HuggingFacePipeline`).

### 4. Text Embeddings
* **Description:** Initial experiments with vectorizing text for semantic understanding.
* **Highlights:** Used `HuggingFaceEmbeddings` to convert standard text into numerical arrays, laying the groundwork for future RAG (Retrieval-Augmented Generation) applications.

## 🚀 How to Run
1. Clone this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file and add your API keys (e.g., `MISTRAL_API_KEY`, `GEMINI_API_KEY`, `HUGGINGFACEHUB_API_TOKEN`).
4. Run Streamlit apps using: `streamlit run app_name.py`