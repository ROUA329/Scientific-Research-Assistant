# 📚 Scientific Papers Analysis Platform (Advanced LLM + RAG)

A platform that lets researchers query scientific papers in PDF format and get contextual answers with **citations of the source passages**.

## ✨ Features
- [x] Text and table extraction from PDFs
- [x] Chunking (document splitting)
- [x] Embedding generation and vector indexing
- [x] Answers with citations to the source passages
- [ ] Hybrid search (BM25 + vector search)
- [ ] Reranking
- [ ] Paper summarization and comparison
- [ ] Automated answer-quality evaluation

## 🏗️ Architecture
PDF → text & table extraction → chunking → embeddings → vector index → retrieval → LLM → answer + citations

<!-- TODO: add an architecture diagram: docs/architecture.png -->

## 🛠️ Tech Stack
Python · TODO (embedding model) · TODO (vector database) · TODO (LLM) · TODO (interface)

## 🚀 Getting Started
```bash
git clone https://github.com/ROUA329/Scientific-Research-Assistant.git
cd Scientific-Research-Assistant
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# TODO: command to run the app
```

## 📸 Demo
<!-- TODO: screenshot or GIF -->

## 🗺️ Roadmap
See the unchecked items in the feature list above.

## 👩‍💻 Author
Roua Hamrouni · Computer Science Engineering student at ENSI
