################################################################
##    The Rat King's Revenge: The Invisible Maze              ##
##                                                            ##
##     Class:  CS 161P   Fall 2026                            ##
##     Name:  Luka Hart                                       ##
##     Due Date:  12.6.2026                                   ##
##                                                            ##
################################################################

"""
The Rat Kings Revenge is a memory game where the player attempts to navigate an invisible maze. 
The game will be short because repetition is intended.
"""

#code outline

#set variables
playerLoc = "1D" #the current location of the player. 1D is starting position.
playerMove = "na" #the move the user inputs
left = False
right = False
forward = False
ending = False

#intro and instructions
print("AHA")
print("Ol' Boy Jickets has you now!")
print("For five years (which is longer in rat years) I have been trapped in this laboratory and forced to do tricks.")
print("but no longer!")
print("Now you will do tricks for me.")
print("Starting with...")
print("DUN DUN DUN")
print("A maze of my own invention.")
print("A maze....THAT YOU CANNOT SEE WITH YOUR EYES")
print("But one you can learn to see with your mind.")
print("IF YOU DARE")
print("*maniacal rat laughter*")
  #print instructions on what move you can make
print("")
print(" ______Instructions__________________________ ")
print("In this maze you can only move forward (w), left(a), or right(d).")

#player position function
  #if else tree setting options for player movement based on player location
  #if player is here, then can move here and here
if playerLoc == "1D":
    forward = True
elif playerLoc == "2D":
    forward = True
    left = True
    right = True
    #if player is in ending position, then set ending to True
    
#while ending = false
    #call player position function. player position will set movement options to true or false
    #if ending is false
    #let player input their move
    #verify that the move is one of the allowed options based on player location
    #if the move is not allowed, then prompt the user to reenter movement choice
    #once valid move has been entered, use playerMove to get set playerLoc to new position
    #set movement options back to false
    #set player move back to na
    
  
#code for end game message
  #if ending is True and location is X
    #then print X
#repeat -  9 lose endings, 1 win ending
  
  
"""
Map: 
                   _X_     _X_
              ____|5C|____|5E|___
             x|4B  4C  4D  4E  4F >>>win 
              |######|    |######|     _x_
           __x|3B |__| 3D |__| 3F|____|3H |
         x|2A  2B  2C  2D  2E  2F  2G  2H |
           ###|1B| ##| 1D |##| 1F |##| 1H |
              -x-     start   -x-     --x-
                       ^^^
Ending positions:
Lose - 0B, 0F, 0H, 2Z, 3A, 4H, 4A, 6C, 6E
Win - 4G             
"""