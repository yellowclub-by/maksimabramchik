# c = 0
# while c<5:
#     print(c)
#     c+=1

# num=10
# num += 1
# print(num)
# num *= 1
# print(num)
# num -= 1
# print(num)
# num /= 1
# print(num)
# x=4
# c=0
# while c<=10:
#     print(f{x}*{c}={x*c})
# cost=int(input(' '))
# mou=1
# while mou<6:
#     print(f"цена {mou} равно {cost*mou}")
#     mou +=1
# goal_price= int(input('вв '))
# balance = 0
# while balance<goal_price:
#     money=int(input('внос '))
#     balance+=money
#     print(f"текущий баланс {balance}")
#     print(f"осталось: {goal_price-balance}")
from random import randint
# num = randint(1,67)
# print(num)
level=1
money=10
while money <= 1000000:
    print(f'Раунд - {level}')
    rand_num=randint(1,2)
    your_num=int(input('угадайте 1 или 2'))
    if rand_num == your_num:
        print(f"поздравляем ваш баланс {money * 10}")
        if money == 100000:
            print('вы милионер нафиг')
            break
        choice=input('продолжить или забрать (y/n)')
        if choice == 'n':
            print(f"Вы забираете {money * 10}")
            break
        else:
          money *= 10
          level += 1  
    else:
        print(f"выпала {rand_num} вы проиграли")
        choice = input('хотите продолжить y/n')
        if choice == "n":
            print('пока')
            break
        else:
            print("йе")
            level=1
            money=10

