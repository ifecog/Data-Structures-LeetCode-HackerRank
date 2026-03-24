"""In a RAG pipeline, you retrieve several text chunks from a vector database to build a context for a Large Language Model. Your context window is limited, so you only want to include the top-k most relevant chunks. The catch? Some chunks might overlap in their source text, leading to redundant information.
Your Task: Write a function that selects the k most relevant chunks. If two chunks overlap, you must discard the one with the lower relevance_score to maximize context quality and avoid redundancy.
Input:

chunks: A list of chunks, where each chunk is represented as [start_token, end_token, relevance_score].
k: An integer representing the desired number of chunks.

Sample Input:
Pythonchunks = [
    [0, 100, 0.85],   # High score
    [50, 150, 0.92],  # High score, but overlaps with the one above
    [200, 300, 0.88],
    [250, 350, 0.88]  # Same score, but overlaps with the one above
]"""

def select_top_k_chunks(chunks: list[list[float]], k: int) -> list[list[float]]:
    # Sort the chunks by the relevance score
    chunks.sort(key=lambda i: i[2], reverse=True)
       
    def overlaps(c1, c2):
        return not (c1[1] <= c2[0] or c2[1] <= c1[0])
    
    selected = []

    for chunk in chunks:
        if len(selected) > k: # stop once we have k chunks
            break
        
        # Check overlap with already selected chunks
        conflict = False
        for chosen in selected:
            if overlaps(chunk, chosen):
                conflict = True
                break
        
        # Keep chunk only if it does not overlap
        if not conflict:
            selected.append(chunk)
    
    return selected


chunks = [
    [0, 100, 0.85],   # High score
    [50, 150, 0.92],  # High score, but overlaps with the one above
    [200, 300, 0.88],
    [250, 350, 0.88]  # Same score, but overlaps with the one above
]
k = 3
print(select_top_k_chunks(chunks, k))