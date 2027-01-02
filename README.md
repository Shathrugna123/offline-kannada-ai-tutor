# Offline Kannada AI Tutor

An offline, AI-powered Kannada learning assistant that helps students ask questions and learn from Kannada textbooks. Teachers can upload a textbook PDF, and students can interact with the AI tutor through a web interface using a laptop, phone or tablet connected to the same local Wi-Fi network.

The system uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant textbook content and generate answers using a locally running language model.

---

## 1. Project Overview

The Offline Kannada AI Tutor is designed to make textbook-based learning accessible without depending on cloud-based AI services.

Teachers upload a Kannada textbook PDF through the Teacher Dashboard. The system extracts the text, processes it into chunks, generates multilingual embeddings and stores the processed information locally.

Students can ask questions in Kannada through the Student Dashboard. The system searches the textbook for relevant information and sends the retrieved context to a local language model to generate an answer.

### Main Objectives

- Provide Kannada textbook-based question answering.
- Run the language model locally.
- Reduce dependence on internet-based AI services.
- Allow teachers to upload and replace textbooks.
- Allow students to access the tutor through phones and laptops.
- Provide textbook page references with answers.

---

## 2. Features

### Teacher Features

- Upload Kannada textbook PDFs.
- Enter book name, class and subject.
- Extract textbook content automatically.
- Process and divide textbook content into chunks.
- Generate multilingual embeddings.
- Replace the currently active textbook.

### Student Features

- Ask questions in Kannada.
- Receive AI-generated answers.
- View textbook page references.
- View previous questions and answers.
- Access the tutor from a phone or laptop on the same Wi-Fi network.

### AI Features

- PDF text extraction using PyMuPDF.
- Nudi-to-Unicode text conversion using Kannadi.
- OCR support for scanned PDF pages.
- Text cleaning and chunking.
- Multilingual semantic search.
- Retrieval-Augmented Generation (RAG).
- Local LLM inference using llama.cpp.

---

## 3. Technology Stack

| Component            | Technology                |
| -------------------- | ------------------------- |
| Programming Language | Python                    |
| Backend              | Django                    |
| API                  | Django REST Framework     |
| Database             | SQLite                    |
| PDF Extraction       | PyMuPDF                   |
| OCR                  | Tesseract OCR             |
| Kannada Conversion   | Kannadi                   |
| Text Processing      | Python                    |
| Embedding Model      | multilingual-e5-small     |
| Embedding Framework  | Sentence Transformers     |
| Vector Search        | NumPy / cosine similarity |
| LLM Runtime          | llama.cpp                 |
| LLM Model            | Dhīr 2B GGUF              |
| Frontend             | HTML, CSS, JavaScript     |
| Version Control      | Git and GitHub            |

---

## 4. System Architecture

```text
                 TEACHER
                    |
                    v
             Teacher Dashboard
                    |
                    v
              Upload PDF
                    |
                    v
             PDF Extraction
                    |
          +---------+---------+
          |                   |
          v                   v
      Digital PDF          Scanned PDF
          |                   |
          v                   v
      Text Extract         OCR
          |                   |
          +---------+---------+
                    |
                    v
            Nudi Conversion
                    |
                    v
              Text Cleaning
                    |
                    v
               Chunking
                    |
                    v
          Multilingual Embeddings
                    |
                    v
             Active Book Data
                    |
                    v
              Student Question
                    |
                    v
             Django REST API
                    |
                    v
             Semantic Search
                    |
                    v
          Retrieve Relevant Chunks
                    |
                    v
             Build RAG Prompt
                    |
                    v
             Local LLM Server
                    |
                    v
             Generate Answer
                    |
                    v
           Answer + Page References
                    |
                    v
             Student Dashboard
```

---

## 5. How RAG Works in This Project

RAG stands for Retrieval-Augmented Generation.

Instead of asking the language model to answer using only its pretrained knowledge, the system retrieves relevant information from the uploaded textbook.

### Step 1: Document Processing

The uploaded PDF is processed to extract text.

### Step 2: Chunking

The extracted text is divided into smaller sections called chunks.

### Step 3: Embedding Generation

The multilingual E5 model converts each chunk into a numerical vector.

The embedding dimension used in this project is 384.

### Step 4: Semantic Retrieval

When a student asks a question, the question is converted into an embedding.

The system compares the question embedding with textbook chunk embeddings using semantic similarity.

### Step 5: Context Construction

The most relevant chunks are selected and combined with their page information.

### Step 6: Answer Generation

The retrieved context and student question are sent to the locally running LLM.

### Step 7: Response

The generated answer and textbook references are returned to the Student Dashboard.

---

## 6. Project Structure

```text
offline-kannada-ai-tutor/
│
├── backend/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── api/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── src/
│   ├── document_processor/
│   │   ├── pdf_extractor.py
│   │   ├── text_cleaner.py
│   │   ├── nudi_converter.py
│   │   └── ocr_extractor.py
│   │
│   ├── embeddings/
│   │   ├── embedding_model.py
│   │   ├── generate_embeddings.py
│   │   └── semantic_search.py
│   │
│   └── rag/
│       ├── rag_pipeline.py
│       ├── prompt_template.py
│       └── llm_client.py
│
├── templates/
│   ├── base.html
│   ├── teacher/
│   │   └── dashboard.html
│   └── student/
│       └── dashboard.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── student.js
│
├── data/
│   ├── textbooks/
│   │   └── uploads/
│   └── processed/
│
├── models/
│   └── dhir/
│       └── dhir-2b-Q4_K_M.gguf
│
├── reference/
│   └── llama2.c/
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

_Note: The structure above represents the main project components. Some generated files, model files and local textbook data are excluded from Git._

---

## 7. System Requirements

The project was developed and tested on a Windows laptop.

| Component   | Development Environment |
| ----------- | ----------------------- |
| OS          | Windows 11              |
| Processor   | Intel Core i5-1240P     |
| RAM         | 8 GB                    |
| GPU         | CPU-based inference     |
| Python      | 3.12.9                  |
| Django      | 6.1.3                   |
| Database    | SQLite                  |
| LLM Runtime | llama.cpp               |

A dedicated NVIDIA GPU is not required for the tested CPU-based setup.

The embedding model and local language model require disk space and RAM. Performance will vary depending on hardware.

---

## 8. Installation and Setup

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Shathrugna123/offline-kannada-ai-tutor.git

cd offline-kannada-ai-tutor
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Install and Configure llama.cpp

Install a Windows-compatible llama.cpp build.

Verify installation:

```powershell
llama-server --version
```

### Step 5: Download the GGUF Model

The project uses the Dhīr 2B GGUF model.

Model repository:

https://huggingface.co/dassomnath/Dhir-2B-GGUF

Download:

`dhir-2b-Q4_K_M.gguf`

Place the model at:

```text
models/dhir/dhir-2b-Q4_K_M.gguf
```

### Step 6: Run Database Migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create an Admin Account

```powershell
python manage.py createsuperuser
```

---

## 9. Running the Application

The project uses two local servers.

### Terminal 1: Start the LLM Server

```powershell
llama-server -m "models\dhir\dhir-2b-Q4_K_M.gguf" --host 127.0.0.1 --port 8080 -c 2048
```

The LLM server runs locally at:

```text
http://127.0.0.1:8080
```

### Terminal 2: Start Django

```powershell
python manage.py runserver 0.0.0.0:8000
```

Open the application:

| Dashboard    | URL                            |
| ------------ | ------------------------------ |
| Teacher      | http://127.0.0.1:8000/teacher/ |
| Student      | http://127.0.0.1:8000/student/ |
| Django Admin | http://127.0.0.1:8000/admin/   |

---

## 10. How to Use

### Teacher Workflow

1. Open the Teacher Dashboard.
2. Enter the textbook name.
3. Enter the class.
4. Enter the subject.
5. Select the Kannada textbook PDF.
6. Upload the textbook.
7. Wait for text extraction, chunking and embedding generation.
8. The uploaded book becomes the active textbook.

### Student Workflow

1. Open the Student Dashboard.
2. Enter the student ID.
3. Type a question in Kannada.
4. Click Ask Tutor.
5. Wait for the local language model to generate an answer.
6. Read the answer and textbook page references.
7. View previous questions in the dashboard.

---

## 11. API Documentation

The project uses Django REST Framework.

### 1. Upload Textbook

**Endpoint**

```http
POST /api/textbooks/upload/
```

**Content-Type**

```text
multipart/form-data
```

**Fields**

| Field      | Type   |
| ---------- | ------ |
| file       | PDF    |
| book_name  | String |
| class_name | String |
| subject    | String |

**Example response**

```json
{
  "message": "Textbook processed successfully",
  "chunks": 574,
  "dimensions": 384
}
```

The exact response may contain additional metadata.

### 2. Ask a Question

**Endpoint**

```http
POST /api/ask/
```

**Content-Type**

```http
application/json
```

**Request**

```json
{
  "student_id": 1,
  "question": "ಮೋಡಗಳು ಹೇಗೆ ರೂಪುಗೊಳ್ಳುತ್ತವೆ?"
}
```

**Response structure**

```json
{
  "history_id": 1,
  "student": 1,
  "question": "ಮೋಡಗಳು ಹೇಗೆ ರೂಪುಗೊಳ್ಳುತ್ತವೆ?",
  "answer": "Generated Kannada answer",
  "sources": [
    {
      "chapter": null,
      "page": 109
    }
  ]
}
```

The answer and source pages depend on the uploaded textbook and retrieved chunks.

---

## 12. Database Models

The project uses SQLite.

### Student

Stores student information.

| Field      | Description           |
| ---------- | --------------------- |
| id         | Student ID            |
| name       | Student name          |
| class_name | Student class         |
| created_at | Account creation time |

### QuestionHistory

Stores student questions and generated answers.

| Field      | Description         |
| ---------- | ------------------- |
| id         | History ID          |
| student    | Related student     |
| question   | Asked question      |
| answer     | Generated answer    |
| sources    | Textbook references |
| created_at | Question timestamp  |

---

## 13. Current Implementation Results

The following results were observed during development and testing.

| Metric                  |                  Result |
| ----------------------- | ----------------------: |
| Test textbook           | Class 6 Science Kannada |
| Total textbook pages    |                     248 |
| Processed chunks        |                     574 |
| Embedding dimensions    |                     384 |
| Embedding model         |   multilingual-e5-small |
| LLM                     |          Dhīr 2B Q4_K_M |
| LLM runtime             |               llama.cpp |
| Backend                 |   Django REST Framework |
| Database                |                  SQLite |
| Laptop access           |                 Working |
| Phone access over Wi-Fi |                 Working |
| Textbook upload API     |                HTTP 201 |
| Student question API    |                HTTP 200 |
| Django restart test     |                  Passed |

**Important:** All 574 chunks were flagged as needing review by the current processing pipeline. This is a review flag, not proof that every chunk is incorrect.

The project has not yet completed a formal 50-question accuracy evaluation or a verified no-internet test.

---

## 14. Limitations

1. Kannada text extraction from legacy Nudi PDFs can produce conversion errors.
2. OCR quality depends on the scanned PDF quality.
3. Some extracted textbook chunks require manual review.
4. The local 2B model may produce incorrect or incomplete answers.
5. Semantic retrieval does not guarantee that the correct passage will always be selected.
6. Textbook chapter metadata is not fully extracted.
7. Student authentication is not implemented; the current student ID field is suitable for an MVP demonstration, not secure multi-user deployment.
8. The current system supports one active textbook at a time.
9. Offline operation has not yet been formally verified.
10. The Django development server is intended for development and trusted local-network testing, not public production deployment.

---

## 15. Future Improvements

- Improve Kannada Nudi conversion accuracy.
- Improve OCR for scanned Kannada textbooks.
- Add Kannada answer quality evaluation.
- Improve semantic retrieval and ranking.
- Add stronger textbook-grounding checks.
- Implement proper student and teacher authentication.
- Add conversation follow-up support.
- Improve handling of questions unrelated to the textbook.
- Add production-ready deployment.
- Optimize model inference for low-memory devices.

---

## 16. Privacy and Offline Operation

The language model runs locally using llama.cpp, and the application communicates with it through a local API.

The Django backend and database also run on the laptop.

However, some dependencies and models must be downloaded during initial setup. The complete application has not yet been formally tested with all internet access disabled.

For local Wi-Fi access, the phone and laptop must be connected to the same reachable network. The laptop firewall must allow the Django server connection.

---

## 17. Author and Repository

**Project:** Offline Kannada AI Tutor

**GitHub:**  
https://github.com/Shathrugna123/offline-kannada-ai-tutor

**Primary Technologies:** Python, Django, RAG, Sentence Transformers, llama.cpp and SQLite.

---

## 18. Conclusion

The Offline Kannada AI Tutor demonstrates how local language models, multilingual embeddings and Retrieval-Augmented Generation can be combined to create a textbook-based Kannada learning assistant.

The project includes textbook processing, semantic retrieval, local AI inference, Django REST APIs, teacher and student dashboards, question history and local Wi-Fi access.

The current implementation is a working MVP. Further improvements are needed in Kannada text quality, answer accuracy, grounding and deployment reliability before it can be considered ready for real classroom use.
