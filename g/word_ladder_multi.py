from collections import defaultdict


def ladderLength(beginWord, endWord, wordList):
    word_set = set(wordList)
    if endWord not in word_set:
        return 0
    
    length = len(beginWord)
    graph = defaultdict(list)
    for word in wordList:
        for i in range(length):
            pattern = word[:i] + "*" + word[i+1:]
            graph[pattern].append(word)
    
    begin_set = {beginWord}
    end_set = {endWord}
    
    visited = set()
    level = 1
    
    while begin_set and end_set:
        # Always expand the smaller set
        if len(begin_set) > len(end_set):
            begin_set, end_set = end_set, begin_set
        
        next_level = set()
        
        for word in begin_set:
            for i in range(length):
                pattern = word[:i] + "*" + word[i+1:]
                
                for neigh in graph[pattern]:
                    # If fronttiers meet
                    if neigh in end_set:
                        return level + 1
                    
                    if neigh not in visited:
                        visited.add(neigh)
                        next_level.add(neigh)
        
        begin_set = next_level
        level += 1
    
    return 0

# Example usage
beginWord = "hit"
endWord = "cog"
wordList = ["hot","dot","dog","lot","log","cog"]

print(ladderLength(beginWord, endWord, wordList))