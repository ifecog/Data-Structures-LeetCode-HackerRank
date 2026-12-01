"""Your music player contains n different songs. You want to listen to goal songs (not necessarily different) during your trip. To avoid boredom, you will create a playlist so that:

Every song is played at least once.
A song can only be played again only if k other songs have been played.
Given n, goal, and k, return the number of possible playlists that you can create. Since the answer can be very large, return it modulo 109 + 7."""

"""
Restating the question with real values:
Your music player contains 3 different songs. You want to listen to 3 songs (not necessarily different) during your trip. To avoid boredom, you will create a playlist so that:

Every song is played at least once.
A song can only be played again only if 1 other songs have been played.

Return the number of possible playlists that you can create. Since the answer can be very large, return it modulo 109 + 7.
"""


from functools import cache

MOD = 10**9 + 7

def numMusicPlaylists(n: int, goal: int, k: int) -> int:

    # dp[length][used] is the number of playlists of length length that have used exactly used unique songs
    
    @cache
    def dp(length, used):
        # Playlist completed
        if length == goal:
            return 1 if used == n else 0
        
        ans = 0
        
        # Play a new song
        if used < n:
            ans += (n - used) * dp(length + 1, used + 1)
            
        # Replay an old song
        if used > k:
            ans += (used - k) * dp(length + 1, used)
        
        return ans % MOD
    
    return dp(0, 0)

n=3
goal=3
k=1
print(numMusicPlaylists(n, goal, k))