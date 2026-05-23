import random
import pygame
#pip install pygame

pygame.mixer.init() #to play sounds 
winSound=pygame.mixer.Sound("win.mp3")
noSound=pygame.mixer.Sound("no.mp3")

#game continue
def continueGame():
    print("0: No\n1: Yes")
    ch=int(input("Do you want to continue(0/1):"))
    if (ch==0):
        print("Thanks for joining in.")
    elif(ch==1):
        print("Let's go for another round.")
        main()

#making a new function so we can have recursive guess trying till we get answer
def evaluation(n,user):
    #check if is our guess is equal to what computer have?
    if (n==user):
        winSound.play()
        print("You guessed it right!!")
        continueGame()

    elif (n>user):
        noSound.play()
        print("Your guess is lower than the number.")
        userGuess(n)
        
    else:
        noSound.play()
        print("Your guess is higher than the number.")
        userGuess(n)
        

#making a function to get user guess and answering if its low or high or you won
def userGuess(n):
    #now we are asking user to guess
    user=int(input("Enter your guess: "))
    evaluation(n,user)

def main():
    n=random.randint(1,100) #we ask computer to assign a random value to n b/w 1 and 100
    print("****System have chosen a no.****")
    userGuess(n)

if __name__=="__main__":
    main()

