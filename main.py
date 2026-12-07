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

#set variables
playerLoc = "1B" #the current location of the player. 1D is starting position.
playerMove = "blank" #the move the user inputs
ending = False #whether or not the player has reached an ending
win = False
tryAgain = ""
#left = False #the validated option to move left (a)
#right = False #the validated option to move right (d)
#forward = False #the validated option to move forward (w)


#intro
print("AHA")
print("Ol' King Jickets has you now!")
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
print("In this maze you can only move forward (w), left(a), or right(d). Your options will be displayed each turn.")

def playerPosition (playerLoc):
  #if else tree setting options for player movement based on player location
  #will print what options are available, and will validate movement options later on if time permits
  if playerLoc == "1B":
    print("You may move: forward (w)")
  elif playerLoc == "2B":
    print("You may move: forward (w), left (a), or right (d)")
  elif playerLoc == "3B":
    print("You may move: forward (w)")
  elif playerLoc == "4B":
    print("You may move: forward (w), left (a) or right (d)")
  elif playerLoc == "4A": #lose ending
    print("You fall down a very deep hole.")
  elif playerLoc == "5B": 
    print("You step on a lego, and everything goes black.")  
  elif playerLoc == "4C":
    print("You may move: forward (w).")
  elif playerLoc == "4D": #win position
    ending = True #win ending
    print("You won! The rat king Jickets faints from shock. You don't know what to do with yourself now.")
  #if player is in ending position, then set ending to True

def changeLoc (playerLoc, playerMove):
  if playerLoc == "1D" and playerMove == "W":
    playerLoc = "2D"
  elif playerLoc == "2D" and playerMove == "W":
    playerLoc = "3D"  
  elif playerLoc == "3D" and playerMove == "W":
    playerLoc = "4D"  
                       
while ending == False: #if ending is false then do these things
  playerPosition(playerLoc) #get player position
  
  leftInput = "A"
  rightInput = "D"
  forwardInput = "W"
  invalid = True
  playerMove = input("Please enter your move: ") #let player input their move
  #verify that the move is one of the allowed options based on player location
  #if the move is not allowed, then prompt the user to reenter movement choice
  #Define what is being sought
  while invalid:
    playerMove = playerMove.upper()  # convert answer to uppercase
  
    #if not what was sought, keep trying until get it
    if playerMove != leftInput and playerMove != rightInput and playerMove != forwardInput:
        playerMove = input("Please enter a valid move: ")
    else:
        invalid = False
        print(f"You entered {playerMove}.")
        
  #once valid move has been entered, use playerMove to get set playerLoc to new position
   #if else tree setting options for player movement based on player location
    #will print what options are available, and will validate movement options later on if time permits
    if playerLoc == "1B" and playerMove == "W":
      playerLoc = "2B"
      
    elif playerLoc == "2B" and playerMove == "W":
      playerLoc = "3B"
    elif playerLoc == "2B" and playerMove == "A":
      playerLoc = "2A"  
      ending = True
      print("You see a piano. The piano seems to be getting bigger? Oh wow, you can even see the details in the keys now. SPLAT.")
    elif playerLoc == "2B" and playerMove == "D":
      playerLoc = "2C"
      ending = True
      print("You stare into what you somehow know to be a dead end. You feel an overwhelming urge to sit down, cry, and never move again. You give in to this idea.")
    
    elif playerLoc == "3B":
      playerLoc = "4B"
      
    elif playerLoc == "4B" and playerMove == "W":
      playerLoc = "5B"
      ending = True
      print("You step on a lego, and everything goes black.")  
    elif playerLoc == "4B" and playerMove == "A":
      playerLoc = "4A"
      ending = True
      print("You fall down a very deep hole.")
    elif playerLoc == "4B" and playerMove == "D":
      playerLoc = "4C"
      
    elif playerLoc == "4C" and playerMove == "W": #Win ending
      playerLoc = "4D"
      ending = True
      win = True
      print("You won! The rat king Jickets faints from shock. You don't know what to do with yourself now... maybe another maze will appear eventually. ")
      
  playerMove = "blank" #set player move back to na

"""
#give player opportunity to go again if they reached an ending but did not win
def redo (playerLoc, ending, win):
  if ending == True and win == False:
    Yes = "A"
    No = "D"
    invalid = True
    tryAgain = input("Would you like to try again? (Y/N) ")  
    
    while invalid:
      tryAgain = tryAgain.upper()  # convert answer to uppercase
    
      #if not what was sought, keep trying until get it
      if tryAgain != Yes and tryAgain != No:
          tryAgain = input("Please Y or N: ")
      else:
          invalid = False
          print(f"You entered {tryAgain}.")
          
      if tryAgain == "Y":
        ending = False
        playerLoc = "1B"
  """
  
"""
Revised Smaller Map: 

            | 5B |
          4A  4B  4C  4D >>>win 
          __| 3B |__
          2A  2B  2C 
            | 1B |
            start 
                       ^^^
Ending positions:
Lose - 2A, 2C, 4A, 5B, 4D
Win - 4D            
"""  
  
"""
Original Map: 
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