from vector_db import create_db, search_db

chunks = [
    {"text": "Python is a programming language used for AI", "page": 1},
    {"text": "ChromaDB is a vector database used to store embeddings", "page": 2},
    {"text": "Streamlit is used to build frontend UI quickly", "page": 3},
]

create_db(chunks)
print(search_db("What is ChromaDB?"))