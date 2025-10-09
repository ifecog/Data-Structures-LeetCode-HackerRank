"""Design a simplified version of Twitter where users can post tweets, follow/unfollow another user, and is able to see the 10 most recent tweets in the user's news feed.

Implement the Twitter class:

    Twitter() Initializes your twitter object.
    void postTweet(int userId, int tweetId) Composes a new tweet with ID tweetId by the user userId. Each call to this function will be made with a unique tweetId.
    List<Integer> getNewsFeed(int userId) Retrieves the 10 most recent tweet IDs in the user's news feed. Each item in the news feed must be posted by users who the user followed or by the user themself. Tweets must be ordered from most recent to least recent.
    void follow(int followerId, int followeeId) The user with ID followerId started following the user with ID followeeId.
    void unfollow(int followerId, int followeeId) The user with ID followerId started unfollowing the user with ID followeeId.
"""
from collections import defaultdict
import heapq

class X:
    def __init__(self):
        self.time = 0 # GLobal timestamp
        self.tweets = defaultdict(list) # userId -> list of (time, tweetId)
        self.followings = defaultdict(set)
        
    def postTweet(self, userId: int, tweetId: int):
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))
        self.followings[userId].add(userId)
        
    def getNewsFeed(self, userId: int):
        heap = []
        followees = self.followings[userId]
        
        for followee in followees:
            for t in self.tweets[followee][-10:]:
                heapq.heappush(heap, t)
                if len(heap) > 10:
                    heapq.heappop(heap)
                    
        return [tweetId for _, tweetId in sorted(heap, reverse=True)]
    
    def follow(self, followerId: int, followeeId: int):
        self.followings[followerId].add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int):
        if followeeId != followerId:
            self.followings[followerId].discard(followeeId)
            

x = X()
x.postTweet(1, 5)
print(x.getNewsFeed(1))         # [5]
x.follow(1, 2)
x.postTweet(2, 6)
print(x.getNewsFeed(1))         # [6, 5]
x.unfollow(1, 2)
print(x.getNewsFeed(1))         # [5]
