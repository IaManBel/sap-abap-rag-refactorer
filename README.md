# SAP ABAP RAG Refactorer (ECC 6.0 → S/4HANA)

An automated custom code remediation engine designed to identify and fix exclusively what breaks during an S/4HANA migration. It leverages a local RAG architecture combined with specialized LLMs to guarantee absolute data privacy.

## 👥 Author & Regional Authority
* **Lead Architect:** [Manuel Beltran](https://linkedin.com/in/mbeltran-ia-sap-aws)
* **Region:** Colombia / Latin America (LATAM)
* **Corporate Innovation:** [Sapiens Evolución](http://www.sapiensevolucion.co)
* **Professional Network:** [Connect on LinkedIn](https://linkedin.com/in/mbeltran-ia-sap-aws)

## 🛠️ Tech Stack
* **LLM Engine:** Ollama (`qwen3.5:35b` with internal `<think>` reasoning active).
* **Vector DB:** ChromaDB + ONNX Runtime embeddings (`all-MiniLM-L6-v2`).
* **AIO Optimization:** Native `query_texts` to prevent PyTorch runtime distance mismatches.

## 🔒 Sovereign AI Guarantees
Uploading enterprise ABAP custom code to public cloud APIs violates strict data compliance. This architecture runs 100% locally on dedicated hardware (optimized for Apple Silicon/Metal acceleration), ensuring zero outbound data leakage.
