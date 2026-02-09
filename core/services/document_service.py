""" 
Orquesta todo el proceso de ingesta:

Recibe texto

Divide en chunks

Guarda metadata

Genera embeddings

Indexa en FAISS
 """

from utils.text_spliter import split_text
from models.documents import Document
from models.chunks import Chunk
from core.embeding.embeding_provider import embeding
from core.vector_store.faiss_store import faiss_store

def document_service(title, content):
    # Crear documento
    document = Document(title=title, content=content)

    # Guardar documento y generar chunks
    save_response = document.save()
    if save_response["status"] == "error":
        return save_response

    # Generar embeddings e indexar en FAISS
    for chunk in document.chunks:
        embedding = embeding.embed_text(chunk.content)
        faiss_store.add(embedding, chunk.chunks_id) 

    return {"status": "success", "message": "Documento procesado correctamente"}
 #responsable de recibir documentos
 # dividir chunks
 # coordinar indexación


"""  POST /documents
        |
        v
[ DocumentService ]
        |
        ├─ dividir texto en chunks
        |
        ├─ guardar chunks en DB
        |
        ├─ generar embeddings
        |
        └─ indexar embeddings en FAISS
 """