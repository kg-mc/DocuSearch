""" Convierte query a embedding

Busca vectores similares

Recupera textos

Arma respuesta final """


#recibir query
# Convertir query a embedding
# buscar vectores similares
#construir respuesta final

from core.embeding.embeding_provider import EmbeddingProvider
from core.vector_store.faiss_store import faiss_store
from models.chunks import Chunk
from models.documents import Document
def search_service(query, top_k=5):
    # Convertir query a embedding
    embeding = EmbeddingProvider()
    query_embedding = embeding.embed_text(query)
    distancias, similar_chunks = faiss_store.search(query_embedding, top_k)
    results = []
    for chunk_id in similar_chunks[0]:  # Extraer la primera fila
        chunk = Chunk()
        document = Document(title="", content="")
        chunk_id = int(chunk_id)  # Convertir numpy.int64 a int de Python
        chunk.assign_content_with_id(chunk_id)
        document_id = chunk.get_document_id(chunk_id)
        document.assign_tittle_with_id(document_id)
        results.append({
            "title": document.title,
            "content": chunk.content,
            
        })

    # Devolver resultados ordenados
    return {"status": "success", "results": results}

""" POST /search
        |
        v
[ SearchService ]
        |
        ├─ generar embedding de la query
        |
        ├─ buscar en FAISS (Top-K)
        |
        ├─ recuperar texto desde DB
        |
        └─ devolver resultados ordenados
 """