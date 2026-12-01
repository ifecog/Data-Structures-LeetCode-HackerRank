from collections import defaultdict, deque


def ladderLength(beginWord: str, endWord: str, wordList: list[str]) -> int:
    word_set = set(wordList)
    if endWord not in word_set:
        return 0
    
    # Ensure beginWord is part of the graph generation even if it's not in wordList
    if beginWord not in word_set:
        wordList.append(beginWord)
        
    length = len(beginWord)
    graph = defaultdict(list)
    
    # Preprocess graph using wildcard structural patterns
    for word in wordList:
        for i in range(length):
            pattern = word[:i] + "*" + word[i+1:]
            graph[pattern].append(word)
    
    # Initialize the two frontiers
    begin_set = {beginWord}
    end_set = {endWord}
    
    # Track overall visited states to prevent cyclical processing
    visited = {beginWord, endWord}
    level = 1
    
    while begin_set and end_set:
        # Optimization Strategy: Always branch out from the smaller frontier 
        if len(begin_set) > len(end_set):
            begin_set, end_set = end_set, begin_set
        
        next_level = set()
        
        for word in begin_set:
            for i in range(length):
                pattern = word[:i] + "*" + word[i+1:]
                
                for neigh in graph[pattern]:
                    # Target check: If the opposite frontier already holds this neighbor,
                    # the forward and backward paths have officially connected.
                    if neigh in end_set:
                        return level + 1
                    
                    if neigh not in visited:
                        next_level.add(neigh)
        
        # Batch-update visited values after processing the full current step
        visited.update(next_level)
        begin_set = next_level
        level += 1
    
    return 0

# Example validation
beginWord = "hit"
endWord = "cog"
wordList = ["hot","dot","dog","lot","log","cog"]

print(f"Shortest path length: {ladderLength(beginWord, endWord, wordList)}")
