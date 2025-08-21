# VisionQ Chatbot (RAG using Mistral + FastAPI + LangChain)

This project is an intelligent chatbot built using FastAPI and LangChain that uses Mistral via Ollama for accurate and context-specific answers. It extracts and cleans visionQTechnology website data, embeds it using FAISS, and serves answers through a REST API. The chatbot can be tested through Swagger UI and integrated into web UIs.

---

## 🔧 Requirements

Make sure Python 3.10+ is installed.

Install dependencies:
```bash
pip install -r requirements.txt
'''
🧩 Steps to Run
1. Scrape website content 
Run scrape.py to extract data:'''
```bash
python scrape.py
'''
2. Clean the text
Run clean.py to format and filter content:'''
```bash
python clean.py
'''
3.Install Ollama:
Download ollama from https://ollama.com/download
and install it in your system 
'''
'''
4. Pull the Mistral model
Use this command to download mistral: '''
```bash
ollama pull mistral (in vs code terminal)
(after it is download,you can see the success message)
'''
5.Start the FastAPI server'''
```bash
uvicorn main:app --reload
'''
🚀 How to Use (Swagger UI)
Once the server is running, open your browser and go to:
http://127.0.0.1:8000/docs
'''
'''
In the /chat POST endpoint, click "Try it out".
Enter your question in the user_query field (e.g., "Where is VisionQ Technology located?").
Click Execute to get the chatbot response.
 '''