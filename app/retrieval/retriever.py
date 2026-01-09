import faiss
import pickle
import numpy as np
from app.config import VECTOR_DB_PATH, TOP_K


class Retriever:
    def __init__(self):
        self.index = faiss.read_index(f"{VECTOR_DB_PATH}/index.faiss")
        with open(f"{VECTOR_DB_PATH}/meta.pkl", "rb") as f:
            self.metadata = pickle.load(f)

    def search(self, query_embedding):
        """
        query_embedding: List[List[float]] or np.ndarray
        Returns: List[metadata]
        """

        # Convert to NumPy float32 with correct shape
        if isinstance(query_embedding, list):
            query_embedding = np.array(query_embedding, dtype="float32")

        # Ensure shape is (1, dim)
        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)

        scores, idxs = self.index.search(query_embedding, TOP_K)

        return [self.metadata[i] for i in idxs[0]]