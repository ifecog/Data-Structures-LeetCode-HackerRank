"""A transformation sequence from word beginWord to word endWord using a dictionary wordList is a sequence of words beginWord -> s1 -> s2 -> ... -> sk such that:

    Every adjacent pair of words differs by a single letter.
    Every si for 1 <= i <= k is in wordList. Note that beginWord does not need to be in wordList.
    sk == endWord

Given two words, beginWord and endWord, and a dictionary wordList, return the number of words in the shortest transformation sequence from beginWord to endWord, or 0 if no such sequence exists."""

from collections import defaultdict, deque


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
        
    queue = deque([(beginWord, 1)])
    visited = {beginWord}
    
    while queue:
        curr_word, level = queue.popleft()
        
        for i in range(length):
            pattern = curr_word[:i] + '*' + curr_word[i+1:]
            
            for neigh in graph[pattern]:
                if neigh == endWord:
                    return level + 1
                
                if neigh not in visited:
                    visited.add(neigh)
                    queue.append((neigh, level + 1))
                    
    return -1


# Example usage
beginWord = "hit"
endWord = "cog"
wordList = ["hot","dot","dog","lot","log","cog"]

print(ladderLength(beginWord, endWord, wordList))


def ladderLength_bi(beginWord, endWord, wordList):
    word_set = set(wordList)
    if endWord not in word_set:
        return 0
    
    length = len(beginWord)
    graph = defaultdict(list)
    for word in wordList:
        for i in range(length):
            pattern = word[:i] + "*" + word[i+1:]
            graph[pattern].append(word)
            
    begin_set = {}
    end_set = {}
    
    visited = set()
    level = 1
    
    while begin_set and end_set:
        if len(begin_set) > len(end_set):
            begin_set, end_set = end_set, begin_set
        
        next_level = set()
        
        for word in begin_set:
            for i in range(length):
                pattern = word[:i] + "*" + word[i+1:]
                
                for nei_word in graph[pattern]:
                    if nei_word in end_set:
                        return level + 1

                    if nei_word not in visited:
                        visited.add(nei_word)
                        next_level.add(nei_word)
        
        begin_set = next_level
        level += 1
    
    return 0