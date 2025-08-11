# ADGM Corporate Agent — Automated Compliance Review with RAG

This project is a FastAPI-based application that processes `.docx` documents for compliance review against ADGM (Abu Dhabi Global Market) rules using Retrieval-Augmented Generation (RAG) with OpenAI’s GPT models.

---

## Features

- Upload `.docx` files via a web interface  
- Detect and highlight red flag terms in the document  
- Identify missing checklist compliance items  
- Perform AI-powered compliance review using RAG and OpenAI GPT  
- Download reviewed documents with AI notes and highlights

---

## Prerequisites

- Python 3.9 or higher  
- OpenAI API key (Get yours at [OpenAI API Keys](https://platform.openai.com/account/api-keys))  
- Required Python packages listed in `requirements.txt`

---

## Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/adgm-corporate-agent.git
   cd adgm-corporate-agent

2.**Create and activate a virtual environment**


python -m venv venv

# On Windows (PowerShell)
.\venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate

3.**Install dependencies**
pip install -r requirements.txt
Set your OpenAI API key as an environment variable

# Windows PowerShell
$env:OPENAI_API_KEY="sk-your-openai-api-key"

# On macOS/Linux
export OPENAI_API_KEY="sk-your-openai-api-key"

4.**Running the Application**
Start the FastAPI server with:
uvicorn app.main:app --reload --port 8000

Open your browser and navigate to: http://127.0.0.1:8000

Use the web interface to upload .docx documents and receive an automated compliance review with highlighted issues and AI-generated notes.

**Project Structure**

adgm-corporate-agent/
├── app/
│   ├── main.py           # FastAPI app and endpoints
│   ├── processor.py      # Document processing and RAG logic
│   └── ...               # Other modules
├── data/
│   ├── uploads/          # Uploaded .docx files
│   ├── adgm_docs/        # Reviewed documents output
│   ├── adgm_index.bin    # FAISS vector index file (must exist)
│   └── adgm_docs.pkl     # Pickled document chunks for RAG context (must exist)
├── static/               # Static files and frontend HTML
├── requirements.txt      # Python dependencies
└── README.md             # This file


**Notes & Recommendations**

OpenAI Quota & Billing:
The AI review feature depends on OpenAI API usage and will consume your quota. Monitor usage on your OpenAI dashboard. If you hit quota limits, the app will show errors on upload.

Environment Variables:
Never commit your API keys or secrets to GitHub. Always use environment variables or secret managers for production.

File Handling:
Uploaded files are saved in data/uploads and processed results are saved in data/adgm_docs. Ensure these directories exist and have proper permissions.

Extending & Customizing:
You can enhance the red flag patterns, checklist items, or modify the RAG prompt to better suit specific compliance rules.

Error Handling:
The app gracefully reports errors but check your server logs if issues arise during processing or AI calls.

Troubleshooting
Upload fails with 500 error and OpenAI API errors:
Likely cause is quota exhaustion or missing/invalid API key. Verify your key and usage limits.

FAISS index or pickle files missing:
The app expects data/adgm_index.bin and data/adgm_docs.pkl to exist. Make sure these are present and correctly generated.

Document highlights or AI notes missing:
Check that your .docx files have sufficient text and that the model and index load correctly.

**License**
This project is provided as-is for educational and evaluation purposes. Modify and extend as needed.

**Contact**
For questions or feedback, reach out to [Prema Sajjanar , premasajjanar2003@gmail.com].

Thank you for checking out the ADGM Corporate Agent! 🚀


---

If you want, I can help you customize it further or generate a `requirements.txt` based on your current pack