import random
def read_guess(attempt,total):
    while True:
        raw = input(f"第{attempt}/{total}次，猜1-100")
        try:
            n = int(raw)
        except ValueError:
            print("请输入数字")
            continue
        if not 1<=n<=100:
            print("请输入1-100的数字")
            continue
        return n

def check(guess,target):
    if guess < target:
        return "小了"
    elif guess > target:
        return "大了"
    else:
        return "猜对了"

def play(total = 7):
    target = random.randint(1,100)
    for attempt in range(1,total+1):
        n = read_guess(attempt,total)
        result = check(n,target)
        if result == "猜对了":
            print(f"猜对了，第{attempt}次")
            return True
        print(result)
    print(f"第{total}次都没中，答案是{target}")
    return False

def main():
    play(7)

if __name__=="__main__":
    main()

