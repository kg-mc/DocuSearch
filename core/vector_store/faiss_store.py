""" Qué hace?

Maneja el índice FAISS

Agrega vectores

Ejecuta búsquedas Top-K """


#almacenar embeddings
# buscar similitud

#guarda vector
# guarda id del fragmento

import faiss
import numpy as np
from core.embeding.embeding_provider import model
dimension = model.get_sentence_embedding_dimension() or 384


class FaissIndex:
    def __init__(self, dimension:int) -> None:
        self.dimension = dimension
        #self.index = faiss.IndexFlatL2(dimension)
        base_index = faiss.IndexFlatL2(dimension)
        self.index = faiss.IndexIDMap(base_index) 
    def get_num_vectors(self):
        return self.index.ntotal
    def add(self, vectors, ids):
        vectors = np.asarray(vectors, dtype=np.float32)
        if vectors.ndim == 1:
            vectors = vectors.reshape(1, -1)
        faiss.normalize_L2(vectors)
        ids = np.array([ids], dtype=np.int64)
        self.index.add_with_ids(vectors, ids)

    def search(self, query, k: int = 5):
        query = np.asarray(query, dtype=np.float32)
        if query.ndim == 1:
            query = query.reshape(1, -1)
        faiss.normalize_L2(query)
        distances, indices = self.index.search(query, k)
        return distances, indices

    def save(self, path: str):
        faiss.write_index(self.index, path)

    def load(self, path: str):
        self.index = faiss.read_index(path)

faiss_store = FaissIndex(dimension)