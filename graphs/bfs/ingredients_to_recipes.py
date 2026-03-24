"""You have information about n different recipes. You are given a string array recipes and a 2D string array ingredients. The ith recipe has the name recipes[i], and you can create it if you have all the needed ingredients from ingredients[i]. Ingredients to a recipe may need to be created from other recipes, i.e., ingredients[i] may contain a string that is in recipes.

You are also given a string array supplies containing all the ingredients that you initially have, and you have an infinite supply of all of them.

Return a list of all the recipes that you can create. You may return the answer in any order.

Note that two recipes may contain each other in their ingredients.

recipes = ["bread", "sandwich", "burger"]
ingredients = [["yeast", "flour"], ["bread", "cheese"], ["sandwich", "patty"]]
supplies = ["yeast", "flour", "cheese", "patty"]"""

from collections import defaultdict, deque

def findAllRecipes(recipes, ingredients, supplies):
    ingredients_to_recipes = defaultdict(list)
    
    # To keep track of the number of ingredients the recipe still needs
    in_degree = {recipe: 0 for recipe in recipes}
    
    for i, recipe in enumerate(recipes):
        for ingredient in ingredients[i]:
            ingredients_to_recipes[ingredient].append(recipe)
            in_degree[recipe] += 1
            
    queue = deque(supplies)
    result = []
    
    while queue:
        ingredient = queue.popleft()
        
        for recipe in ingredients_to_recipes[ingredient]:
            in_degree[recipe] -= 1
            
            if in_degree[recipe] == 0:
                result.append(recipe)
                queue.append(recipe)
                
                
    return result
        
# Example usage
recipes = ["bread", "sandwich", "burger"]
ingredients = [["yeast", "flour"], ["bread", "cheese"], ["sandwich", "patty"]]
supplies = ["yeast", "flour", "cheese", "patty"]
print("Recipes that can be created:", findAllRecipes(recipes, ingredients, supplies))