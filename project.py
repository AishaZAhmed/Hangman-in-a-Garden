
#Hangman game for CS50 project
from word import words
import random


def get_word():
    #pick random word
    word = random.choice(words)
    return word.lower()

def play(word):
    word_completion = "_" * len(word) #______
    guessed = False #initial state of the game

    #defining a few lists
    guessed_letters = [] #holds letters user guessed
    guessed_words = [] #holds words user guesses
    tries = 6
    print("\nWelcome to Hangman in the Garden! 🌸")
    print(show_hangman(tries)) #display the full body
    print("Hint: There are",len(word),"letters")
    print(word_completion)
    print("\n")

    while not guessed and tries > 0:
        guess = input("Please guess a letter or word: ").lower() #beginning of game, storing input of user into guess

        #guessing a letter
        if len(guess) == 1 and guess.isalpha():
            if guess in guessed_letters:
                print("You already guessed", guess)

            elif guess not in word:
                print(guess, "letter is not the word")
                tries -=1
                guessed_letters.append(guess)
            else:
                print("Yes, in word!")
                guessed_letters.append(guess)
                word_as_list = list(word_completion) #conversion from string to list; converts current word completion with underscores into a list so it can be modified.
                indicies = [i for i, letter in enumerate(word) if letter == guess] #This line is creating a list of all the positions (indices) in the string word
                #where the character matches the user's guess.
                for index in indicies: #this for loop updates the word completion list with the guessed letter at the correct positions.
                    word_as_list[index] = guess
                word_completion= "".join(word_as_list) #converting back to string, word completion is a string that represents the current state of the word being guessed
                if "_" not in word_completion: #if there are no more underscores, the word has been guessed (yay!)
                    guessed = True

        #guessing a word
        elif len(guess) == len(word) and guess.isalpha():
            if guess in guessed_words:
                print("You already guessed the word", guess)
            elif guess!=word:
                print(guess, "is not the word")
                tries=tries-1
            else:
                guessed=True
                word_completion=word
        else:
            print("not a valid guess")
        print(show_hangman(tries))
        print(word_completion)
        print("\n")
    if guessed:
         print("YOU GUESSED THE WORD!") #for having guessed a word
    else:
        print("YOU LOST!")
        print("The word was "+word)

    return {
        "guessed_letters": guessed_letters,
        "guessed_words": guessed_words,
        "tries": tries
    }


def show_hangman(tries):
    stages = [
    """
    🌸 --------
    🌸 |      |
    🌸 |     (×_×)
    🌸 |     /|\\
    🌸 |      |
    🌸 |     / \\
    🌸 sorry..
    """, """

    🌸 --------
    🌸 |      |
    🌸 |LAST CHANCE
    🌸 |
    🌸 |
    🌸 |
    🌸🌸🌸🌸🌸
    """,
    """
    🌸 --------
    🌸 |      |waitt
    🌸 |     (•‿•)
    🌸 |
    🌸 |
    🌸 |
    🌸🌸🌸🌸🌸
    """,
    """
    🌸 --------
    🌸 |      |save me
    🌸 |     (•‿•)
    🌸 |      |
    🌸 |      |
    🌸 |
    🌸🌸🌸🌸🌸
    """,
    """
    🌸 --------
    🌸 |      |hel-
    🌸 |     (•‿•)
    🌸 |     /|
    🌸 |      |
    🌸 |
    🌸🌸🌸🌸🌸
    """,
    """
    🌸 --------
    🌸 |      |oop!
    🌸 |     (✿◠‿◠)
    🌸 |     /|\\
    🌸 |      |
    🌸 |
    🌸🌸🌸🌸🌸
    """,
    """
    🌸 --------
    🌸 |      |yay
    🌸 |     (✿╹◡╹)
    🌸 |     /|\\
    🌸 |      |
    🌸 |     /
    🌸🌸🌸🌸🌸
    """
]
    return stages[tries]


def main():
    word = get_word() #calling this function
    play(word)
    while input("Play again? Y/N?").upper() =="Y":
        word=get_word()
        play(word)


if __name__ == "__main__":
    main()
