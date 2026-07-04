import numpy as np
from sentence_transformers import SentenceTransformer

from src.dataset.evaluation_dataset import Document
from src.retrieval.base_retriever import BaseRetriever

class InMemoryRetriever(BaseRetriever):
    def __init__(self, documents: list[Document], model_name:str="sentence-transformers/all-MiniLM-L6-v2"):
        self.documents = documents
        self.model = SentenceTransformer(model_name)
        
        self.document_texts = [doc.text for doc in documents]
        self.document_embeddings = self.model.encode(
            self.document_texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
    
    def retrieve(self, query:str, top_k:int) -> list[dict]:
        query_embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
        
        similarities = np.dot(
            self.document_embeddings, query_embedding
        )
        
        ranked_indexes = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        
        for index in ranked_indexes:
            doc = self.documents[index]
            
            results.append({
                "document_id": doc.id,
                "text":doc.text,
                "category": doc.category,
                "score": float(similarities[index])
            })
        return results    