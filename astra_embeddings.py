import numpy as np
import joblib
import os
from sentence_transformers import SentenceTransformer, util
import torch

class AstraEmbeddingEngine:
    """
    Local Semantic Retrieval Engine for Astra v6.0.
    Uses Multilingual Sentence-Transformers for semantic understanding.
    """
    def __init__(self, model_name='distiluse-base-multilingual-cased-v1'):
        print(f"Loading Semantic Engine ({model_name})...")
        device = 'cuda' if torch.cuda.is_available() else 'cpu'
        self.model = SentenceTransformer(model_name, device=device)
        self.disease_names = []
        self.embeddings = None
        self.cache_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "astra_vector_index.joblib")

    def build_index(self, diseases_dict):
        """
        Convert the knowledge base into semantic vectors.
        Includes both English and raw symptom terms for better matching.
        """
        self.disease_names = list(diseases_dict.keys())
        descriptions = []
        
        for name, info in diseases_dict.items():
            # Include disease name and symptoms multiple times to boost significance
            symptoms_str = " ".join(info["symptoms"])
            # We create a descriptive prompt that emphasizes the symptoms
            context = f"The medical condition {name} is characterized by: {symptoms_str}."
            descriptions.append(context)
        
        print(f"Building Multilingual Index for {len(self.disease_names)} conditions...")
        self.embeddings = self.model.encode(descriptions, convert_to_tensor=True)
        
        joblib.dump({
            "names": self.disease_names,
            "embeddings": self.embeddings
        }, self.cache_path)
        print(f"Semantic Index saved to {self.cache_path}")

    def load_index(self):
        if os.path.exists(self.cache_path):
            data = joblib.load(self.cache_path)
            self.disease_names = data["names"]
            self.embeddings = data["embeddings"]
            return True
        return False

    def search(self, query, top_k=3, assistant_norm=None):
        """
        Semantic search with optional query normalization.
        """
        if self.embeddings is None:
            if not self.load_index():
                return []
        
        # If a normalizer is provided, search for BOTH the raw and normalized query
        # and take the best score.
        queries = [query]
        if assistant_norm:
            norm_q = assistant_norm.normalize(query)
            if norm_q != query:
                queries.append(norm_q)
        
        best_hits = {}
        for q in queries:
            query_emb = self.model.encode(q, convert_to_tensor=True)
            hits = util.semantic_search(query_emb, self.embeddings, top_k=top_k*2)[0]
            for hit in hits:
                d_name = self.disease_names[hit['corpus_id']]
                best_hits[d_name] = max(best_hits.get(d_name, 0), hit['score'])
        
        # Sort and return
        sorted_hits = sorted(best_hits.items(), key=lambda x: x[1], reverse=True)
        return [{"disease": name, "score": score} for name, score in sorted_hits[:top_k]]

if __name__ == "__main__":
    from common_diseases import COMMON_DISEASES
    from astra_models import MedicalTextNormalizer
    
    engine = AstraEmbeddingEngine()
    engine.build_index(COMMON_DISEASES)
    norm = MedicalTextNormalizer()
    
    test_queries = [
        "Mera pet mein aag lag rahi hai",
        "Sar ke ek taraf dard hai aur ulti lagti hai",
        "Peeche ki kamar mein dard ho raha hai"
    ]
    
    for q in test_queries:
        print(f"\nQuery: {q}")
        res = engine.search(q, assistant_norm=norm)
        for r in res:
            print(f"- {r['disease']} (Score: {r['score']:.4f})")
