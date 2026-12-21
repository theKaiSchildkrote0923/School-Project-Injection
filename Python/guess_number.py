import random

x = random.randint(1, 101)

while True:
    guess = int(input("請輸入："))
    if guess != x:
        if guess < x:
            print("不是{guess}喔！比{guess}大。".format(guess = guess))
        elif guess > x:
            print("不是{guess}喔！比{guess}小。".format(guess = guess))
        continue
    elif guess == x:
        print("猜中了，答案是{x}。".format(x = x))
        break