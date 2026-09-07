"""You are given a text log file containing a chat room transcript. Each line follows the format:
HH:MM <username> message text here
Multiple users can appear in the transcript. Parse the file and return the top n most talkative users, ranked by total word count across all their messages. In case of a tie, rank alphabetically by username.
Return a list of dicts, each containing the username and their total word count."""

import heapq
from collections import defaultdict


def parse_chat_log(filepath: str) -> dict[str, int]:
    word_counts = defaultdict(int)
    
    with open(filepath, 'r') as f:
        for line in f:
            parts = line.strip().split()
            
            if len(parts) < 3:
                continue
            
            username = parts[1][1:-1]
            message_words = parts[2:]
            word_counts[username] += len(message_words)
    
    return word_counts


def parse_chat_log1(log: str) -> dict[str, int]:
    word_counts = defaultdict(int)
    
    for line in log.strip().split("\n"):
        parts = line.strip().split()
        
        if len(parts) < 3:
            continue
        
        username = parts[1][1:-1]
        message_words = parts[2:]
        word_counts[username] += len(message_words)
    
    return word_counts

def top_n_talkative(word_counts: dict[str, int], n: int) -> list[tuple[str, int]]:
    heap = []
    
    for username, count in word_counts.items():
        heapq.heappush(heap, (count, username))
        if len(heap) > n:
            heapq.heappop(heap)
        
    return sorted(heap, key=lambda i: (-i[0], i[1]))

def top_n_from_log(log: str, n: int) -> list[dict]:
    word_counts = parse_chat_log(log)
    n = min(n, len(word_counts))
    top = top_n_talkative(word_counts, n)
    return [{"username": u, "word_count": c} for c, u in top]
        

log = """
10:00 <alice> Hi! What's up?
10:01 <bob> Hey
10:03 <alice> Dinner?
10:04 <john> I'm down! But only if it isn't vegan.
10:05 <bob> Sure, I know a great place downtown
10:06 <alice> Perfect see you at 8
10:07 <john> Works for me
"""
print(top_n_from_log("g/chat.txt", 2))