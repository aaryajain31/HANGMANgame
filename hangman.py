import random
  
stages = [
"""
+------
|    0
|  --|--
|    |
|  -- -- 
|
""",
"""
+------
|    0
|  --|--
|    |
|
|
""",
"""
+------
|    0
|  --|--
|    
|
|
""",
"""
+------
|    0
|  --|--
|    
|
|
""",
"""
+------
|    0
|    |
|    
|
|
""",
"""
+------
|    0
|    
|    
|
|
""",
"""
+----
|    
|    
|    
|
|
"""
]



##################################################################################
words = [
"apple", "river", "sky", "chair", "music", "stone", "cloud", "bread", "tiger", "light","pencil", "mirror", "train", "flower", "sugar", "window", "bottle", "paper", "star", "ocean","grass", "phone", "mountain", "coffee", "watch", "shoe", "tree", "clock", "road", "pillow","cake", "bridge", "sun", "book", "table", "rain", "fire", "sand", "bus", "kite",
"leaf", "ice", "spoon", "pen", "horse", "beach", "lamp", "shirt", "snow", "cup","door", "ring", "wind", "garden", "bag", "car", "moon", "ball", "fish", "forest",
"hat", "breadstick", "map", "juice", "frog", "keyboard", "spoonful", "riverbank", "notebook", "ladder","hammer", "cloudless", "thunder", "rocket", "cookie", "pillowcase", "bicycle", "tunnel", "feather", "clockwork","planet", "diamond", "shadow", "castle", "rocketship", "valley", "storm", "dragon", "island", "candle"
]
print()
random_word = random.choice(words)
print(random_word)


#################################################
lives =6

length = len(random_word)
print(length)

blank = "_"
for space in range (1,length):
    blank =blank+"_"
print(blank)

print()
################################################

game_over = False

correct_letters =[]

while not game_over:

    guess = input("Guess the letter : ").lower()
    display =""

    for letter in random_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print(display)

    if guess not in random_word:
        lives -= 1
        if lives == 0:
            game_over=True
            print("******************You Lose**********************")

    if "_" not in display :
        game_over = True
        print("******************You Win**********************")

    print(stages[lives])



