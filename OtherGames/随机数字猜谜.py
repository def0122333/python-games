import sys
import random
input("数字炸弹游戏(禁止输入不是数字的字符)")
while True:
    num = random.randint(0, 99)
    a = 0
    c = 100
    b = input(f"炸弹在{a}——{c}内,请输入你选择的数；")
    a, b, c = int(a), int(b), int(c)
    s = (a + c) / 2
    if b != num:
        while b != num:
            a, b, c = int(a), int(b), int(c)
            if b >= c or b == c or b <= a or b == a:
                b = input(f"禁止输入不在{a}——{c}内的数字，请重新输入")
            elif b == num:
                if input("BOOM!!!    我去，你的运气怎么这么差,竟然中了，是否再来一次？(y/n)") != 'y':
                    sys.exit(0)
            elif a <= b <= c:
                if b >= num:
                    c = b
                    if a + 1 == num and c - 1 == num:
                        q = input("我去,你的运气怎么这么差,竟然没得选了，不如我来帮你一把。BOOM!!!    是否再来一次？(y/n)")
                        if q != 'y':
                            sys.exit(0)
                    else:
                        b = input(f"炸弹在{a}——{c}以内,请输入你选择的数；")
                elif b <= num:
                        a = b
                        if a + 1 == num and c - 1 == num:
                            if input("我去,你的运气怎么这么差,竟然没得选了，不如我来帮你一把。BOOM!!!    是否再来一次？(y/n)") != 'y':
                                sys.exit(0)
                        else:
                            b = input(f"炸弹在{a}——{c}以内,请输入你选择的数；")
    else:
        if input("BOOM!!!    我去，你的运气怎么这么差,竟然一下子就中了，难道你鸿运当头了，是否再来一次？(y/n)") != 'y':
            sys.exit(0)