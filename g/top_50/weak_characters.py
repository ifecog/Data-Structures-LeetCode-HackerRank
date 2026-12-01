"""You are playing a game that contains multiple characters, and each of the characters has two main properties: attack and defense. You are given a 2D integer array properties where properties[i] = [attacki, defensei] represents the properties of the ith character in the game.

A character is said to be weak if any other character has both attack and defense levels strictly greater than this character's attack and defense levels. More formally, a character i is said to be weak if there exists another character j where attackj > attacki and defensej > defensei.

Return the number of weak characters."""

def numberOfWeakCharacters(properties):
    # Sort attack descending. If attacks match, sort defense ascending.
    properties.sort(key=lambda x: (-x[0], x[1]))
    
    weak_count = 0
    max_defense = 0
    
    # Since attack is decreasing, we only need to look back 
    # to see if ANY previously processed character had a higher defense.
    for _, defense in properties:
        if defense < max_defense:
            weak_count += 1
        else:
            max_defense = max(max_defense, defense)
            
    return weak_count


# Example usage
properties = [[1, 5], [10, 4], [4, 3]]
print(numberOfWeakCharacters(properties))