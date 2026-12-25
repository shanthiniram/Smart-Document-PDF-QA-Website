import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="pdf_chunks")

def create_db(chunks):
    global collection
    try:
        client.delete_collection(name="pdf_chunks")
    except:
        pass
    collection = client.create_collection(name="pdf_chunks")
    texts = [c["text"] for c in chunks]
    embeddings = model.encode(texts).tolist()
    collection.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=texts,
        embeddings=embeddings,
        metadatas=[{"page": c["page"]} for c in chunks]
    )
    print(f"Database ready: {len(chunks)} chunks stored in ChromaDB")

def search_db(question, top_k=3):
    q_embedding = model.encode([question]).tolist()
    results = collection.query(query_embeddings=q_embedding, n_results=top_k)
    output = []
    for text, meta in zip(results["documents"][0], results["metadatas"][0]):
        output.append({"text": text,"page": meta["page"]})
    return output
