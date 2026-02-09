from fastapi import FastAPI
from api.routes import documents, search
from config import test_conection_db
from core.vector_store.faiss_store import faiss_store
app = FastAPI()

app.include_router(documents.router)
app.include_router(search.router)


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/health")
def health_check():
    try:
        db_response = test_conection_db()
        return {"status": "ok", "db_time": db_response}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    
@app.get("/vector-info")
def vector_info():
    return {"dimension": faiss_store.get_num_vectors()}


