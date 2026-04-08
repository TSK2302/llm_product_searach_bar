from fastapi import FastAPI, UploadFile, File
from app.services.embedding import embed_text, embed_image
from app.services.search import search_vectors
from app.services.reranker import rerank

app = FastAPI()


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/search/text")
def search_text(query: str):
    vec = embed_text(query)

    results = search_vectors(vec)

    return rerank(query, results)


@app.post("/search/image")
def search_image(file: UploadFile = File(...)):
    vec = embed_image(file.file)
    return search_vectors(vec)