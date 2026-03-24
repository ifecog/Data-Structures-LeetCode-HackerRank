"""You are given a 0-indexed integer array players, where players[i] represents the ability of the ith player. You are also given a 0-indexed integer array trainers, where trainers[j] represents the training capacity of the jth trainer.

The ith player can match with the jth trainer if the player's ability is less than or equal to the trainer's training capacity. Additionally, the ith player can be matched with at most one trainer, and the jth trainer can be matched with at most one player.

Return the maximum number of matchings between players and trainers that satisfy these conditions."""

def matchPlayersAndTrainers(players, trainers):
    players.sort()
    trainers.sort()
    
    i = j = 0
    matches = 0
    
    while i < len(players) and j < len(trainers):
        if players[i] <= trainers[j]:
            matches += 1
            i += 1
            j += 1
        else:
            j += 1
    
    return matches