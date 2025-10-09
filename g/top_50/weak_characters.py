"""You are playing a game that contains multiple characters, and each of the characters has two main properties: attack and defense. You are given a 2D integer array properties where properties[i] = [attacki, defensei] represents the properties of the ith character in the game.

A character is said to be weak if any other character has both attack and defense levels strictly greater than this character's attack and defense levels. More formally, a character i is said to be weak if there exists another character j where attackj > attacki and defensej > defensei.

Return the number of weak characters."""

def numberOfWeakCharacters(properties):
    # Sort attack by DESC, defence by ASC
    properties.sort(key=lambda i: (-i[0], i[1]))
    
    max_defence = 0
    weak = 0
    
    for attack, defence in properties:
        if defence < max_defence:
            weak += 1
        else:
            max_defence = defence
    
    return weak

# Example usage
properties = [[1, 5], [10, 4], [4, 3]]
print(numberOfWeakCharacters(properties))