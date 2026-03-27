import random

words=["hangman","python","laptop","game","code"]

word=random.choice(words)
guess_letter=[]
attempts=6

print("Welcome to Hangman game!\n")

display=["_"] * len(word)

while attempts>0 and "_" in display:
    print("\nwords :"," ".join(display))
    print("Attempt left :",attempts)

    guess=input("Enter a letter :").lower()

    if guess in guess_letter:
        print("You already guessed it right!")
        continue

    guess_letter.append(guess)

    if guess in word:
        print("Good guess!")

        for i in range(len(word)):
            if word[i]==guess:
                display[i]=guess

    else:
        print("Wrong guess!")
        attempts-=1    

if "_" not in display:
    print("\nCongratulation!,You guessed the word :",word)
else:
    print("\nGame Over!  The word was :",word)