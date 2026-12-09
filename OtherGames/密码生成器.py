import string
import random
input("欢迎使用密码生成器!")
while True:
    a = input("请问您是要纯数字(1)还是纯字母(2)还是数字加字母(3)?")
    if a == '1':
        y = input("请输入密码位数:")
        y = int(y)
        s = string.digits
        z = ''.join(random.choice(s) for _ in range(y))
        input(f"您的新密码为:{z}")
    elif a == '2':
        y = input("请输入密码位数:")
        y = int(y)
        s = string.ascii_letters
        z = ''.join(random.choice(s) for _ in range(y))
        input(f"您的新密码为:{z}")
    else:
        y = input("请输入密码位数:")
        y = int(y)
        s = string.ascii_letters + string.digits
        z = ''.join(random.choice(s) for _ in range(y))
        input(f"您的新密码为:{z}")
    if input("是否继续?(y/n)") != 'y':
        break