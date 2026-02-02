import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class EndeeClient:
    def __init__(self, *args, **kwargs):
        self.index = {}
        self.metadata = {}

    def create_index(self, index_name, dimension, metric="cosine"):
        self.index[index_name] = []
        self.metadata[index_name] = []
        return {"status": "created", "index": index_name}

    def insert_vectors(self, index_name, vectors, ids, metadata=None):
        if index_name not in self.index:
            raise KeyError(index_name)

        for v, m in zip(vectors, metadata):
            self.index[index_name].append(np.array(v))
            self.metadata[index_name].append(m)

        return {"status": "inserted", "count": len(vectors)}

    def search(self, index_name, query_vector, top_k=5, filter=None):
        if index_name not in self.index:
            raise KeyError(index_name)

        vectors = self.index[index_name]
        metas = self.metadata[index_name]

        sims = cosine_similarity([query_vector], vectors)[0]
        top_idx = sims.argsort()[::-1][:top_k]

        return {
            "results": [
                {"score": float(sims[i]), "metadata": metas[i]}
                for i in top_idx
            ]
        }

    def get_index_info(self, index_name):
        if index_name not in self.index:
            raise KeyError(index_name)
        return {"count": len(self.index[index_name])}
