#FOOD THING
task = input()

food_list = eval(input())
cuisines, ratings = {}, {}

for (food, cuisine) in zip(food_list[0], food_list[1]):
    cuisines[food] = cuisine

for (food, rating) in zip(food_list[0], food_list[2]):
    ratings[food] = rating

while True:
    task = input()
    if task == ("End"):
        exit()

    elif task == ("changeRating"):
        [food, new_rating] = input().split()
        ratings[food] = new_rating
        
    elif task == ("highestRated"):
        cuisine_1 = input()
        food_list = [food for food, cuisine in cuisines.items() if  cuisine== cuisine_1 ]
        highest_rate = 0
        highest_rated_food = None
        for food in food_list:
            if ratings[food] > highest_rate:
                highest_rate = ratings[food]
                highest_rated_food = food
        print(food)
