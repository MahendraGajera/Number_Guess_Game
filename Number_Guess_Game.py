import random
while True:
    win_number = random.randint(1, 100)
    counter = 1
    print("\n---New Game Started!---")

    while True:
        try:
            usernumber = int(input("Enter Your Guess Between (1-100) or '0' for quit The Game: "))
            
            if usernumber < 1 or usernumber > 100:
                print("Please Enter Valid Number For Game!")
                continue

            if usernumber == 0:
                exit()
            
            if usernumber == win_number:
                print(f"|---Congratulation!! You Won in {counter} attempts ---|")
                break
            elif usernumber > win_number:
                print("Too High...")
            else:
                print("Too Low...")
    
            counter += 1
        except ValueError:
            print("Invalid input! Please enter Valid number.")