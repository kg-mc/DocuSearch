from sentence_transformers import SentenceTransformer
import numpy as np
model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

class EmbeddingProvider:
    def embed_text(self, text: str) -> np.ndarray:
        return np.array(model.encode(text, convert_to_tensor=False))

embeding = EmbeddingProvider()