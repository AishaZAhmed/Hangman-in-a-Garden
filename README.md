Read Me File



# Hangman in the Garden!🌸

    #### Video Demo: https://youtu.be/xdK5ppDME78?si=w9xG_NB3htARzCD8

    #### Description:
    Hangman in the Garden is a creative take on the regular hangman. The game takes place in a minimalist garden, and all of the word options to the game are fruits, which corresponds to the overall theme.

    After the welcome message, you see the first stage of hangman, a hint, and an option to either guess and letter or word. Once you guess, it will either tell you if the letter you guessed is in the word, or that the word you guessed is in the word. When guessing a word, it has to be a realistic guess, meaning that the word guessed should have the number of letters given to you in the hint.

    You have 6 tries to start with, and if you guess a letter incorrect, it will -1 from the number of tries and then display a stages with one part of its body less at a time. The character will warn you when you are nearing towards losing the game with messages, such as "LAST CHANCE."

    As you guess letters, if they are in the word, the line will update with the letter you guessed in the corresponding position of the word. If you successfully guess the word, you will recieve a message stating you won, and the chance to play again. Similarly, when you lose, it states that you have lost, with again, the option to play again (enter Y/N).

    The three main functions implemented are the following: get_word(), play(), and show_hangman(). The function get_word() aims to get a random word from a list found in another file called word.py, and returns the word in lower case. Then, play() takes in that word as a parameter and this function deals with all logistics of the game (i.e. when you input a valid/invalid letter/word). The function play() contains many if-statements to display an appropriate game-move based on the players input. It also has two lists, one for guessed words and another for guessed letters. Therefore, when a player re-guesses a word or letter, it will output a message that you've already guessed this since the guess was already appended into the list of guessed word/letters. The third function, show_hangman() is a list with the stages of hangman, from beginning to end stages of the game.

    The main function calls the get_word function and stores it into a varaiable called word. It then calls the function sending in word as parameter. In this function it also deals with the play again option, if user enters Y, they will be able to play again.

    I chose this game-design because it makes the game very simple and easy to play. There are no fancy graphics, just ASCII art, but the stage of hangman and line can update with every move you make, which makes it more interactive. The character is more complex than the regular stick figure which is overall more visually appealing to look at.

    There is also a test_project.py file made. This tests several aspects of the program, such as if the get_word() function returns in lower case or not, and in play() when you put "apple", and guess a, does that work? Lastly, in show_hangman(),  checking that the ASCII art is displayed or not.

    Thank you for reading, enjoy the game! 🌸🌸🌸


