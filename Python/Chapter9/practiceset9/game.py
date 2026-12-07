import random

def game():
    print("Your playing the game..")
    score = random.randint(1,62)
    # search the hi score 
    with open("Python/Chapter9/practiceset9/hiscore.txt") as f:
        hiscore = f.read()
        if hiscore != "":
            hiscore = int(hiscore)
        else:
            hiscore = 0

    print("Your score: ",score)
    if score >int(hiscore):
        # write this hisocre into the file
        with open("Python/Chapter9/practiceset9/hiscore.txt","w") as f:
                f.write(str(score))
    return score 
game()