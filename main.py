import turtle

turtle1=turtle.Turtle()
screen = turtle.Screen()

screen.bgcolor(255,239,213)

player1=turtle.Turtle()
player2=turtle.Turtle()

player1.color(102,178,255)
player2.color(255,102,102)

turtle1.hideturtle()
player1.hideturtle()
player2.hideturtle()

turtle1.speed(0)
turtle1.color("Black")
turtle1.pensize(1)

#draw grid

def drawLine(x,y):
  turtle1.penup()
  turtle1.goto(x,y)
  turtle1.pendown()
  turtle1.forward(300)

def drawSquare():
  turtle1.penup()
  turtle1.goto(-150,150)
  turtle1.pendown()
  for a in range(4):
    turtle1.forward(300)
    turtle1.left(90)

#drawSquare()

def createPoints(x,y,a):
  turtle1.penup()
  turtle1.goto(x,y)
  turtle1.write(a)

playerOneWins=0
playerTwoWins=0
ties=0

scoreboard=turtle.Turtle()

scoreboard.speed(0)
scoreboard.hideturtle()

def playAgain():
  playerOneWins=0
  playerTwoWins=0
  ties=0
  
  scoreboard.penup()
  scoreboard.goto(-250,-180)
  scoreboard.write("Scoreboard",font=["Source Sans Pro",14,"bold"])
  scoreboard.goto(-250,-185)
  scoreboard.pendown()
  scoreboard.color(128,0,0)
  scoreboard.forward(92)
  scoreboard.color("black")
  scoreboard.penup()
  scoreboard.goto(-250,-203)
  scoreboard.write("Player 1 Wins: "+str(playerOneWins),font=["Source Sans Pro",12,"normal"])
  scoreboard.goto(-250,-223)
  scoreboard.write("Player 2 Wins: "+str(playerTwoWins),font=["Source Sans Pro",12,"normal"])
  scoreboard.goto(-250,-243)
  scoreboard.write("Ties: "+str(ties),font=["Source Sans Pro",12,"normal"])
    
  turtle1.clear()

  drawLine(-150,50)
  drawLine(-150,-50)
  turtle1.right(90)
  drawLine(-50,150)
  drawLine(50,150)
  
  createPoints(-105,95,"1a")
  createPoints(-5,95,"2b")
  createPoints(95,95,"3c")
  createPoints(-105,0,"4d")
  createPoints(-5,0,"5e")
  createPoints(95,0,"6f")
  createPoints(-105,-105,"7g")
  createPoints(-5,-105,"8h")
  createPoints(95,-105,"9i")
  
  #introudce players
  
  turtle1.penup()
  
  turtle1.goto(-250,250)
  turtle1.color(128,0,0)
  turtle1.write("TIC TAC TOE",font=["Source Sans Pro",16,"normal"])
  
  turtle1.goto(-250,245)
  turtle1.left(90)
  turtle1.pendown()
  turtle1.forward(130)
  
  turtle1.right(90)
  
  turtle1.penup()
  
  turtle1.color("black")
  
  turtle1.goto(-275,225)
  turtle1.write("How to play: Each player will choose where they want to place their choice either by pressing a number",font=["Source Sans Pro",10,"normal"])
  
  turtle1.goto(-275,205)
  turtle1.write("from 1-9 or by pressing a letter from a-i. Press the space bar to reset and 'z' to quit at any time. Have fun!",font=["Source Sans Pro",10,"normal"])
  
  turtle1.goto(-250,180)
  turtle1.write("Player 1: Cross (1-9)",font=["Source Sans Pro",11,"bold"])
  
  turtle1.goto(-250,160)
  turtle1.write("Player 2: Circle (a-i)",font=["Source Sans Pro",11,"bold"])
  
playAgain()

#create functions for circle

player2.right(90)
player2.speed(0)

abc=0
adg=0
aei=0
beh=0
cfi=0
ceg=0
DEF=0
ghi=0
  
onea=0
twob=0
threec=0
fourd=0
fivee=0
sixf=0
seveng=0
eighth=0
ninei=0

total=0

totalcircle=0
totalcross=0

def checkError():
  global onea
  global twob
  global threec
  global fourd
  global fivee
  global sixf
  global seveng
  global eighth
  global ninei
  global oneTwoThree
  global oneFourSeven
  global oneFiveNine
  global twoFiveEight
  global threeFiveSeven
  global threeSixNine
  global fourFiveSix
  global sevenEightNine
  global total
  global totalcircle
  global totalcross
  if onea>=2 or twob>=2 or threec>=2 or fourd>=2 or fivee>=2 or sixf>=2 or seveng>=2 or eighth>=2 or ninei>=2 or total>9 or totalcircle>5 or totalcross>5 or totalcircle-totalcross>=2 or totalcross-totalcircle>=2:
    player1.penup()
    player1.goto(-250,-275)
    player1.clear()
    player1.color("black")
    player1.write("Error. Reset.")
    player1.color(255,51,51)
    global abc
    global adg
    global aei
    global beh
    global cfi
    global ceg
    global DEF
    global ghi
    player2.clear()
    abc=0
    adg=0
    aei=0
    beh=0
    cfi=0
    ceg=0
    DEF=0
    ghi=0
    onea=0
    twob=0
    threec=0
    fourd=0
    fivee=0
    sixf=0
    seveng=0
    eighth=0
    ninei=0
    oneTwoThree=0
    oneFourSeven=0
    oneFiveNine=0
    twoFiveEight=0
    threeFiveSeven=0
    threeSixNine=0
    fourFiveSix=0
    sevenEightNine=0
    total=0
    totalcircle=0
    totalcross=0

def drawCircle1a():
  global abc
  global adg
  global aei
  global onea
  global total
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(-60,105)
  player2.pendown()
  player2.begin_fill()
  for x in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  abc+=1
  adg+=1
  aei+=1
  onea+=1
  total+=1
  totalcircle+=1
  check_victory()
  checkError()
 
def drawCircle2b():
  global abc
  global beh
  global twob
  global total
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(40,105)
  player2.pendown()
  player2.begin_fill()
  for v in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  player2.penup()
  abc+=1
  beh+=1
  twob+=1
  total+=1
  totalcircle +=1
  print(abc)
  check_victory()
  checkError()
  
def drawCircle3c():
  global abc
  global cfi
  global ceg
  global threec
  global total
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(140,105)
  player2.pendown()
  player2.begin_fill()
  for x in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  abc+=1
  cfi+=1
  ceg+=1
  threec+=1
  total+=1
  totalcircle +=1
  print(abc)
  check_victory()
  checkError()
  
def check_victory():
  global abc
  global adg
  global aei
  global DEF
  global beh
  global ceg
  global cfi
  global ghi
  global oneTwoThree
  global oneFourSeven
  global oneFiveNine
  global twoFiveEight
  global threeFiveSeven
  global threeSixNine
  global fourFiveSix
  global sevenEightNine
  global total
  global totalcircle
  global totalcross
  global playerOneWins
  global playerTwoWins
  global ties
  if abc==3 or adg==3 or aei==3 or DEF==3 or beh==3 or ceg==3 or cfi==3 or ghi==3:
    player2.penup()
    player2.goto(-250,-290)
    player2.color(255,102,102)
    player2.write("PLAYER 2 WINS!! Press the space bar to play again or the 'z' to quit!")
    playerTwoWins+=1
    scoreboard.clear()
    scoreboard.penup()
    scoreboard.goto(-250,-180)
    scoreboard.write("Scoreboard",font=["Source Sans Pro",14,"bold"])
    scoreboard.goto(-250,-185)
    scoreboard.pendown()
    scoreboard.color(128,0,0)
    scoreboard.forward(92)
    scoreboard.color("black")
    scoreboard.penup()
    scoreboard.goto(-250,-203)
    scoreboard.write("Player 1 Wins: "+str(playerOneWins),font=["Source Sans Pro",12,"normal"])
    scoreboard.goto(-250,-223)
    scoreboard.write("Player 2 Wins: "+str(playerTwoWins),font=["Source Sans Pro",12,"normal"])
    scoreboard.goto(-250,-243)
    scoreboard.write("Ties: "+str(ties),font=["Source Sans Pro",12,"normal"])
  elif oneTwoThree==3 or oneFourSeven==3 or oneFiveNine==3 or twoFiveEight==3 or threeSixNine==3 or fourFiveSix==3 or sevenEightNine==3 or threeFiveSeven==3:
    player1.penup()
    player1.goto(-250,-290)
    player1.color(102,178,255)
    player1.write("PLAYER 1 WINS!! Press the space bar to play again or the 'z' to quit!")
    playerOneWins+=1
    scoreboard.clear()
    scoreboard.penup()
    scoreboard.goto(-250,-180)
    scoreboard.write("Scoreboard",font=["Source Sans Pro",14,"bold"])
    scoreboard.goto(-250,-185)
    scoreboard.pendown()
    scoreboard.color(128,0,0)
    scoreboard.forward(92)
    scoreboard.color("black")
    scoreboard.penup()
    scoreboard.goto(-250,-203)
    scoreboard.write("Player 1 Wins: "+str(playerOneWins),font=["Source Sans Pro",12,"normal"])
    scoreboard.goto(-250,-223)
    scoreboard.write("Player 2 Wins: "+str(playerTwoWins),font=["Source Sans Pro",12,"normal"])
    scoreboard.goto(-250,-243)
    scoreboard.write("Ties: "+str(ties),font=["Source Sans Pro",12,"normal"])
  elif total==9 and totalcircle>=4 and totalcross>=4:
    player1.penup()
    player1.goto(-250,-290)
    player1.color("blue")
    player1.write("TIE!! Press the space bar to play again or the 'z' to quit!")
    ties+=1
    scoreboard.clear()
    scoreboard.penup()
    scoreboard.goto(-250,-180)
    scoreboard.write("Scoreboard",font=["Source Sans Pro",14,"bold"])
    scoreboard.goto(-250,-185)
    scoreboard.pendown()
    scoreboard.color(128,0,0)
    scoreboard.forward(92)
    scoreboard.color("black")
    scoreboard.penup()
    scoreboard.goto(-250,-203)
    scoreboard.write("Player 1 Wins: "+str(playerOneWins),font=["Source Sans Pro",12,"normal"])
    scoreboard.goto(-250,-223)
    scoreboard.write("Player 2 Wins: "+str(playerTwoWins),font=["Source Sans Pro",12,"normal"])
    scoreboard.goto(-250,-243)
    scoreboard.write("Ties: "+str(ties),font=["Source Sans Pro",12,"normal"])
    print(ties)
  
def drawCircle4d():
  global total
  global adg
  global DEF
  global fourd
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(-60,5)
  player2.pendown()
  player2.begin_fill()
  for a in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  DEF+=1
  adg+=1
  fourd+=1
  total+=1
  totalcircle +=1
  check_victory()
  checkError()

def drawCircle5e():
  global DEF
  global aei
  global beh
  global ceg
  global fivee
  global total
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(40,5)
  player2.pendown()
  player2.begin_fill()
  for a in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  DEF+=1
  aei+=1
  beh+=1
  ceg+=1
  fivee+=1
  total+=1
  totalcircle+=1
  check_victory()
  checkError()
  
def drawCircle6f():
  global DEF
  global cfi
  global sixf
  global total
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(140,5)
  player2.pendown()
  player2.begin_fill()
  for a in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  DEF+=1
  cfi+=1
  sixf+=1
  total+=1
  totalcircle+=1
  check_victory()
  checkError()
  
def drawCircle7g():
  global adg
  global ghi
  global ceg
  global seveng
  global total
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(-60,-95)
  player2.pendown()
  player2.begin_fill()
  for a in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  adg+=1
  ghi+=1
  ceg+=1
  seveng+=1
  total+=1
  totalcircle+=1
  check_victory()
  checkError()

  
def drawCircle8h():
  global beh
  global ghi
  global eighth
  global total
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(40,-95)
  player2.pendown()
  player2.begin_fill()
  for a in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  beh+=1
  ghi+=1
  eighth+=1
  total+=1
  totalcircle+=1
  check_victory()
  checkError()
  
def drawCircle9i():
  global aei
  global cfi
  global ghi
  global ninei
  global total
  global totalcircle
  player2.color(255,102,102)
  player2.penup()
  player2.goto(140,-95)
  player2.pendown()
  player2.begin_fill()
  for a in range(36):
    player2.forward(7)
    player2.right(10)
  player2.end_fill()
  aei+=1
  cfi+=1
  ghi+=1
  ninei+=1
  total+=1
  totalcircle+=1
  check_victory()
  checkError()

#create screen functions for circles
  
turtle1.penup()
turtle1.goto(0,0)

screen.onkey(drawCircle1a,"a")
screen.onkey(drawCircle2b,"b")
screen.onkey(drawCircle3c,"c")
screen.onkey(drawCircle4d,"d")
screen.onkey(drawCircle5e,"e")
screen.onkey(drawCircle6f,"f")
screen.onkey(drawCircle7g,"g")
screen.onkey(drawCircle8h,"h")
screen.onkey(drawCircle9i,"i")

screen.listen()

#create functions for squares

player1.speed(0)
player1.pensize(6)

oneTwoThree=0
oneFourSeven=0
oneFiveNine=0

twoFiveEight=0

threeFiveSeven=0
threeSixNine=0

fourFiveSix=0

sevenEightNine=0

def drawCross1a():
  global total
  global oneTwoThree
  global oneFourSeven
  global oneFiveNine
  global onea
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(-127,130)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(-127,73)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  oneTwoThree+=1
  oneFourSeven+=1
  oneFiveNine+=1
  onea+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()
  print(oneTwoThree)
    
def drawCross2b():
  global oneTwoThree
  global twoFiveEight
  global twob
  global total
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(-27,130)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(-27,73)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  oneTwoThree+=1
  twoFiveEight+=1
  twob+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()
  print(oneTwoThree)
  
def drawCross3c():
  global oneTwoThree
  global threeFiveSeven
  global threeSixNine
  global threec
  global total
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(73,130)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(73,73)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  oneTwoThree+=1
  threeFiveSeven+=1
  threeSixNine+=1
  threec+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()
  print(oneTwoThree)
  
def drawCross4d():
  global oneFourSeven
  global fourFiveSix
  global fourd
  global total
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(-127,30)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(-127,-27)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  oneFourSeven+=1
  fourFiveSix+=1
  fourd+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()

def drawCross5e():
  global oneFiveNine
  global twoFiveEight
  global threeFiveSeven
  global fourFiveSix
  global fivee
  global total
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(-27,30)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(-27,-27)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  oneFiveNine+=1
  twoFiveEight+=1
  threeFiveSeven+=1
  fourFiveSix+=1
  fivee+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()
  
def drawCross6f():
  global threeSixNine
  global fourFiveSix
  global sixf
  global total
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(73,30)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(73,-27)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  threeSixNine+=1
  fourFiveSix+=1
  sixf+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()
  
def drawCross7g():
  global oneFourSeven
  global threeFiveSeven
  global sevenEightNine
  global seveng
  global total
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(-127,-70)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(-127,-127)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  oneFourSeven+=1
  threeFiveSeven+=1
  sevenEightNine+=1
  seveng+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()
  
def drawCross8h():
  global twoFiveEight
  global sevenEightNine
  global eighth
  global total
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(-27,-70)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(-27,-127)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  twoFiveEight+=1
  sevenEightNine+=1
  eighth+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()

def drawCross9i():
  global oneFiveNine
  global threeSixNine
  global sevenEightNine
  global ninei
  global total
  global totalcross
  player1.color(102,178,255)
  player1.penup()
  player1.goto(73,-70)
  player1.pendown()
  player1.right(45)
  player1.forward(80)
  player1.penup()
  player1.goto(73,-127)
  player1.pendown()
  player1.left(90)
  player1.forward(80)
  player1.right(45)
  oneFiveNine+=1
  threeSixNine+=1
  sevenEightNine+=1
  ninei+=1
  total+=1
  totalcross+=1
  check_victory()
  checkError()

#create screen controls for squares

player1.penup()
player1.goto(0,0)

screen.onkey(drawCross1a,"1")
screen.onkey(drawCross2b,"2")
screen.onkey(drawCross3c,"3")
screen.onkey(drawCross4d,"4")
screen.onkey(drawCross5e,"5")
screen.onkey(drawCross6f,"6")
screen.onkey(drawCross7g,"7")
screen.onkey(drawCross8h,"8")
screen.onkey(drawCross9i,"9")

screen.listen()

#create reset function 

def reset():
  global abc
  global adg
  global aei
  global beh
  global cfi
  global ceg
  global DEF
  global ghi
  global onea
  global twob
  global threec
  global fourd
  global fivee
  global sixf
  global seveng
  global eighth
  global ninei
  global oneTwoThree
  global oneFourSeven
  global oneFiveNine
  global twoFiveEight
  global threeFiveSeven
  global threeSixNine
  global fourFiveSix
  global sevenEightNine
  global total
  global totalcircle
  global totalcross
  player1.clear()
  player2.clear()
  abc=0
  adg=0
  aei=0
  beh=0
  cfi=0
  ceg=0
  DEF=0
  ghi=0
  oneTwoThree=0
  oneFourSeven=0
  oneFiveNine=0
  twoFiveEight=0
  threeFiveSeven=0
  threeSixNine=0
  fourFiveSix=0
  sevenEightNine=0
  onea=0
  twob=0
  threec=0
  fourd=0
  fivee=0
  sixf=0
  seveng=0
  eighth=0
  ninei=0
  total=0
  totalcircle=0
  totalcross=0
  
player1.penup()
player1.goto(0,0)

screen.onkey(reset,"space")
screen.listen()
  
turtle1.penup()
turtle1.goto(0,0)

def quit():
  global playerOneWins
  global playerTwoWins
  global ties
  scoreboard.clear()
  turtle1.clear()
  player1.clear()
  player2.clear()
  turtle1.penup()
  turtle1.goto(-200,50)
  turtle1.write("Player 1 won "+str(playerOneWins)+" times!",font=["Source Sans Pro",12,"normal"])
  turtle1.goto(-200,30)
  turtle1.write("Player 2 won "+str(playerTwoWins)+" times!",font=["Source Sans Pro",12,"normal"])
  turtle1.goto(-200,10)
  turtle1.write("You tied "+str(ties)+" times!",font=["Source Sans Pro",12,"normal"])
  turtle1.goto(-200,-10)
  turtle1.write("I hope you enjoyed! If you'd like to play again, press 0!",font=["Source Sans Pro",12,"normal"])
  turtle1.left(90)
  playerOneWins=0
  playerTwoWins=0
  ties=0

screen.onkey(quit,"z")
screen.onkey(playAgain,"0")

screen.listen()
turtle.done()