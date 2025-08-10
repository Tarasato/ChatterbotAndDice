#6552410005 กรรชัย สิงห์โคต
import random

def roll_dice():
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    return dice1, dice2

def play_game():
    print("====================================================")
    print("เกมทายแต้มลูกเต๋า โดย 6552410005 กรรชัย สิงห์โคต")
    print("====================================================")
    
    user_guess = int(input("กรุณาทายแต้มลูกเต๋า (2-12): "))
    
    dice1, dice2 = roll_dice()
    
    total = dice1 + dice2
    print(f"\nผลการทอยลูกเต๋า: {dice1} + {dice2} = {total}")
    
    if user_guess == total:
        print("ยินดีด้วย คุณทายถูก!!!")
    else:
        print("เสียใจด้วย คุณทายผิด!!!")

play_game()
