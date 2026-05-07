import random

m=["red", "blue", "yellow"]

while True:
    y=input("Choose a colour: Red, Blue, Yellow")
    computer=random.choice(m)

    print("computer🎆😊:", computer)
    print("Player👌:",y )

    
    if y==computer :
        print("you win !!.😊")
        break

    else:
        print("sorry try again 😢😢😥😭💔")