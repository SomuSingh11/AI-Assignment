import re

# --- 1. Our Document Corpus (Q&A pairs) ---
# We treat each (query, response) pair as a "document"
corpus = {
    'doc1': {
        'query': "What is Artificial Intelligence?",
        'response': "AI is the simulation of human intelligence in machines."
    },
    'doc2': {
        'query': "What is BFS?",
        'response': "BFS (Breadth-First Search) is a graph traversal algorithm that explores neighbors first."
    },
    'doc3': {
        'query': "What is DFS?",
        'response': "DFS (Depth-First Search) is a graph traversal algorithm that explores as far as possible."
    },
    'doc4': {
        'query': "Compare BFS and DFS",
        'response': "BFS finds the shortest path. DFS is more memory efficient."
    },
    'doc5': {
        'query': "What is an A* algorithm?",
        'response': "A* (A-star) is an optimal pathfinding algorithm using heuristics."
    }
}

# --- Utility Function to Tokenize Text ---
def tokenize(text):
    """
    Simple tokenizer: lowercase, remove punctuation, split by space.
    """
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text) # Remove punctuation
    tokens = set(text.split()) # Use a set to count each word once per doc
    return tokens

# --- 2. Build the Inverted Index ---
def build_inverted_index(corpus):
    """
    Creates an inverted index from the corpus.
    Index format: { 'word': {'doc1', 'doc2', ...}, ... }
    """
    inverted_index = {}
    
    for doc_id, content in corpus.items():
        # We index the "query" field to find the right document
        tokens = tokenize(content['query'])
        
        for token in tokens:
            if token not in inverted_index:
                inverted_index[token] = set()
            inverted_index[token].add(doc_id)
            
    return inverted_index

# --- 3. Search the Index ---
def search(query, index, corpus):
    """
    Performs a search using the inverted index.
    Finds documents that match ALL words in the query.
    """
    query_tokens = tokenize(query)
    
    if not query_tokens:
        return "Please enter a search term."

    # Get the set of matching doc_IDs for the first word
    try:
        matching_docs = index[list(query_tokens)[0]].copy()
    except KeyError:
        return "No results found." # First word isn't in any doc

    # Find the *intersection* with the rest of the query words
    for token in query_tokens:
        if token in index:
            matching_docs.intersection_update(index[token])
        else:
            return "No results found." # A word isn't in the index
            
    # --- Retrieve the responses ---
    if not matching_docs:
        return "No results found."
        
    # For this simple system, we just return all matches.
    # A real system would rank them (e.g., using TF-IDF).
    results = []
    for doc_id in matching_docs:
        results.append(corpus[doc_id]['response'])
        
    return "\n".join(results)

# --- Run the Search System ---
if __name__ == "__main__":
    
    # 1. Build the index
    my_index = build_inverted_index(corpus)
    
    print("--- Inverted Index Search System ---")
    print("Corpus Indexed. Ready for search.")
    # print("Index:", my_index) # Uncomment to see the full index
    
    # 2. Run searches
    print("\nQuery: 'What is BFS?'")
    print(f"Result: {search('What is BFS?', my_index, corpus)}")
    
    print("\nQuery: 'graph algorithm'")
    print(f"Result: {search('graph algorithm', my_index, corpus)}")
    
    print("\nQuery: 'BFS and DFS'")
    print(f"Result: {search('BFS and DFS', my_index, corpus)}")
    
    print("\nQuery: 'Heuristics'")
    print(f"Result: {search('Heuristics', my_index, corpus)}")