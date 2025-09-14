from sentence_transformers import SentenceTransformer
from sentence_transformers import util

model = SentenceTransformer('all-MiniLM-L6-v2')

def semantic_similarity(prompt, reference):
    emb1 = model.encode(prompt, convert_to_tensor=True)
    emb2 = model.encode(reference, convert_to_tensor=True)
    similarity = util.pytorch_cos_sim(emb1, emb2)
    return similarity.item()

# Example usage
if __name__ == "__main__":
    generated_prompt = "What does the factorial function compute recursively?"
    reference_prompt = "Explain how factorial works using recursion."
    score = semantic_similarity(generated_prompt, reference_prompt)
    print(f"Semantic similarity score: {score:.4f}")
