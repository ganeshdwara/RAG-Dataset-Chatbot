
# RAG-Based College FAQ Chatbot

## 1. Project Overview

This project is a Retrieval-Augmented Generation (RAG) based chatbot that answers college-related questions using a predefined FAQ dataset.

It retrieves relevant information from the dataset and uses a Large Language Model (LLM) to generate answers based on the retrieved context.

## 2. Technologies Used

- Python
- Pandas
- Sentence Transformers
- FAISS
- Groq API
- Streamlit
- NumPy

## 3. Project Architecture

1. Dataset Loading – Loads college FAQ data.
2. Data Preprocessing – Converts FAQ records into text documents.
3. Embedding Generation – Converts documents into numerical vectors using Sentence Transformers.
4. Vector Storage – Stores vectors using FAISS.
5. Retrieval – Finds relevant documents based on the user's question.
6. Answer Generation – Uses the Groq API to generate answers from retrieved context.
7. User Interface – Streamlit provides an interactive chatbot interface.

## 4. Project Structure

```

RAG_Dataset_Chatbot/
│
├── data/
│   └── college_faq.csv
├── screenshots/
│   ├── home.png
│   ├── successful_answer.png
│   ├── fallback_response.png
│   └── retrieved_sources.png
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── preprocessing.py
│   ├── retriever.py
│   ├── vector_store.py
│   └── chatbot.py
│
├── app.py
├── README.md
├── requirements.txt
├── test_report.md
└── .gitignore

```

## 5. Installation

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd RAG_Dataset_Chatbot
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure the API key

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

## 6. Run the Application

```bash
streamlit run app.py
```

## 7. Features

- College FAQ question answering.
- Semantic search using Sentence Transformers.
- Vector similarity search using FAISS.
- LLM-based answer generation.
- Context-based responses.
- Fallback for questions outside the dataset.
- Retrieved source display.
- Chat history.
- Clear chat option.

## 8. Sample Questions

1. How can I apply for admission?
2. What are the library timings?
3. What is the annual BTech fee?
4. Are scholarships available?
5. Does the college provide hostel accommodation?
6. Who is the Prime Minister of India?

The chatbot answers questions based on the provided FAQ dataset.
For questions outside the dataset, it returns a fallback response.


## 9. Testing

The chatbot was tested with 10 questions, including relevant college questions and unrelated questions.

All 10 test cases passed.

See `test_report.md` for the detailed test results.

## 10. Security

The Groq API key is stored in an environment file and should not be committed to GitHub.

## 11. Conclusion

This project demonstrates how Retrieval-Augmented Generation can be used to build a question-answering chatbot using Python, vector search and Large Language Models.
