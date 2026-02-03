import turtle
from random import choice

scale = 40
t = turtle.Turtle()

t.speed(0)
t.hideturtle()

def disp_hangman(stage):
    global t, scale
    t.clear()
    t.penup()
    t.goto(0, 0)
    t.seth(0)
    t.pendown()

    # Stage 1: Base
    t.forward(scale * 2)
    if stage < 1:
        return
    t.backward(scale)
    # Stage 2: Stand
    t.seth(90)
    t.forward(scale * 4)
    if stage < 2:
        return
    # Stage 3: Hanger
    t.seth(180)
    t.forward(scale)
    if stage < 3:
        return
    # Stage 4: Rope
    t.seth(270)
    t.forward(scale)
    if stage < 4:
        return
    # Stage 5: Head
    t.seth(180)
    t.circle(scale // 3)
    if stage < 5:
        return
    # Stage 6: Body
    t.seth(270)
    t.penup()
    t.forward(scale // 1.5)
    t.pendown()
    t.forward(scale)
    if stage < 6:
        return
    # Stage 7: Right Arm
    t.right(30)
    t.forward(scale // 2)
    t.backward(scale // 2)
    if stage < 7:
        return
    # Stage 8: Left Arm
    t.left(60)
    t.forward(scale // 2)
    t.backward(scale // 2)
    if stage < 8:
        return
    # Stage 9: Right Leg
    t.seth(90)
    t.forward(scale // 1.5)
    t.seth(270)
    t.right(30)
    t.forward(scale // 2)
    t.backward(scale // 2)
    if stage < 9:
        return
    # Stage 10: Left Leg
    t.left(60)
    t.forward(scale // 2)
    t.backward(scale // 2)
    if stage < 10:
        return
    # Final Stage: "DEAD"
    t.seth(90)
    t.penup()
    t.forward(scale // 1.8)
    t.seth(180)
    t.forward(scale // 4)
    t.write("DEAD")


# Define categories and their corresponding words
categories = {
    "Animals": ["elephant", "giraffe", "kangaroo", "penguin", "dolphin", "tiger", "lion", "zebra", "gorilla", "panda",
        "koala", "cheetah", "rhino", "hippo", "crocodile", "alligator", "flamingo", "peacock", "ostrich", "owl",
        "eagle", "falcon", "parrot", "toucan", "shark", "whale", "octopus", "jellyfish", "seahorse", "lobster",
        "crab", "turtle", "frog", "toad", "snake", "lizard", "chameleon", "gecko", "antelope", "bison",
        "buffalo", "camel", "deer", "moose", "wolf", "fox", "bear", "polar bear", "panda bear", "raccoon"],

    "Countries": ["canada", "brazil", "japan", "germany", "australia", "france", "italy", "spain", "mexico", "india",
        "china", "russia", "argentina", "egypt", "kenya", "nigeria", "south africa", "sweden", "norway", "finland",
        "denmark", "netherlands", "belgium", "switzerland", "austria", "greece", "turkey", "thailand", "vietnam", "indonesia",
        "malaysia", "philippines", "new zealand", "ireland", "united kingdom", "portugal", "poland", "ukraine", "saudi arabia", "united arab emirates",
        "qatar", "israel", "iran", "iraq", "pakistan", "bangladesh", "nepal", "sri lanka", "colombia", "peru"],

    "Food": ["pizza", "sushi", "pasta", "burger", "taco", "burrito", "nachos", "sandwich", "salad", "soup",
        "steak", "chicken", "fish", "lobster", "shrimp", "rice", "noodles", "dumplings", "curry", "sausage",
        "bacon", "pancakes", "waffles", "omelette", "donut", "cake", "pie", "cookie", "ice cream", "yogurt",
        "cheese", "bread", "croissant", "bagel", "muffin", "brownie", "cupcake", "pudding", "custard", "macaroni",
        "lasagna", "ravioli", "quiche", "fajita", "enchilada", "quesadilla", "hummus", "guacamole", "salsa", "churros"],

    "Sports": ["soccer", "basketball", "tennis", "cricket", "volleyball", "baseball", "rugby", "hockey", "golf", "swimming",
        "running", "cycling", "boxing", "wrestling", "karate", "judo", "taekwondo", "gymnastics", "skiing", "snowboarding",
        "surfing", "skateboarding", "badminton", "table tennis", "archery", "fencing", "rowing", "sailing", "diving", "triathlon",
        "marathon", "weightlifting", "powerlifting", "crossfit", "climbing", "kayaking", "canoeing", "polo", "lacrosse", "handball",
        "water polo", "figure skating", "ice skating", "roller skating", "horse racing", "bullfighting", "sumo wrestling", "bobsleigh", "curling", "biathlon"]
}

def play_game():
    # Let the player choose a category
    print("Choose a category:")
    for category in categories:
        print(f"- {category}")

    chosen_category = input("Enter the category name: ").strip().lower()  # Convert input to lowercase
    while chosen_category not in {cat.lower() for cat in categories}:  # Compare lowercase versions
        print("Invalid category. Please choose from the list.")
        chosen_category = input("Enter the category name: ").strip().lower()

    # Get the correct category name (with proper capitalization)
    chosen_category = next(cat for cat in categories if cat.lower() == chosen_category)

    # Choose a random word from the selected category
    word = choice(categories[chosen_category])
    correct = set()
    wrong = set()
    MAX_GUESSES = 10
    num_guesses = 0

    # Create a list of functions to draw the hangman at each stage
    draw_functions = [lambda stage=i: disp_hangman(stage) for i in range(11)]

    # Initial hangman drawing
    disp_hangman(num_guesses)

    while num_guesses < MAX_GUESSES:
        print(MAX_GUESSES - num_guesses, 'guesses left')
        clue = [letter if letter in correct else '-' for letter in word]
        print(' '.join(clue))
        if wrong:
            print('Wrong:', ' '.join(sorted(list(wrong))))

        guess = input('Guess? ').lower()
        if guess in correct or guess in wrong:
            print('You already guessed that')
            continue  # Skip the rest of the loop and don't reduce tries

        if guess == word:
            print('Right! You guessed the word:', word)
            break
        if len(guess) > 1:
            print('Wrong')
            num_guesses += 1  # Increment tries for incorrect word guesses
        else:
            if guess in word:
                print('Right')
                correct.add(guess)
                if all(letter in correct for letter in word):
                    print('Congratulations! You guessed the word:', word)
                    break
            else:
                print('Wrong')
                wrong.add(guess)
                num_guesses += 1  # Increment tries for incorrect letter guesses
                draw_functions[len(wrong)]()  # Update the hangman drawing

    if num_guesses >= MAX_GUESSES:
        print('You lost! The word was:', word)
        draw_functions[10]()  # Draw the final "DEAD" stage

# Main game loop
while True:
    play_game()
    replay = input("Do you want to play again? (yes/no): ").strip().lower()
    if replay != "yes":
        print("Thanks for playing! Goodbye!")
        break