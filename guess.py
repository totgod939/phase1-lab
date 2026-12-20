import random
target = random.randint(1,100)
guessed = False
for i in range(1,8):
    guess = int(input("猜1-100:"))
    if guess<target :
        print("小了")
    elif guess > target:
        print("大了")
    else:
        print("猜对了")
        guessed = True
        break
if not guessed:
    print(f"七次都没中，答案是{target}")
