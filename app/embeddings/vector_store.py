import faiss
import pickle
import os
import numpy as np
from app.config import VECTOR_DB_PATH


class VectorStore:
    def __init__(self, dim: int):
        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []
        os.makedirs(VECTOR_DB_PATH, exist_ok=True)

    def add(self, embeddings, metadatas):
        """
        embeddings: List[List[float]] or np.ndarray
        metadatas: List[dict]
        """

        # Convert to NumPy float32 array (FAISS requirement)
        if isinstance(embeddings, list):
            embeddings = np.array(embeddings, dtype="float32")

        self.index.add(embeddings)
        self.metadata.extend(metadatas)

    def save(self):
        faiss.write_index(self.index, f"{VECTOR_DB_PATH}/index.faiss")
        with open(f"{VECTOR_DB_PATH}/meta.pkl", "wb") as f:
            pickle.dump(self.metadata, f)