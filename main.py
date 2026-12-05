import random
answer = random.randint(0, 100)
max_tries = 7
tries = 0
guessed = False
min=0
max=100
print("猜数字游戏开始！数字在 0 到 100 之间。")
print("你一共有", max_tries, "次机会。")
while tries < max_tries:
    guess = int(input("请输入第" + str(tries + 1) + "次猜测："))
    while guess < 0 or guess > 100:
        guess = int(input("请输入0到100之间的整数："))
    tries = tries + 1
    if guess > answer:
        if guess>min and guess<max:
         max=guess
         print("太大了！答案在",min,"到",max,"之间")
        else:
         print("答案不在范围内，请输入",min,"到",max,"之间的数")
    elif guess < answer:
        if guess > min and guess < max:
         min=guess
         print("太小了！答案在",min,"到",max,"之间")
        else:
         print("答案不在范围内，请输入",min,"到",max,"之间的数")
    else:
        print("猜对了！答案就是", answer)
        print("你一共猜了", tries, "次。")
        guessed = True
        break
    if tries < max_tries:
        print("你还有", max_tries - tries, "次机会。")
if guessed == False:
    print("很遗憾，机会用完了。正确答案是", answer, "。")