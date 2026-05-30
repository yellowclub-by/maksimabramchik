# age = 19
# if age < 12:
#     print('вы не допущен')
# else:
#     if age <= 17:
#         print('вы проходите')
#     else:
#      if age > 50:
#         print('вы проходите очень взрослые')
#      else:
#         print('вы проходите взрослый')
# age = 8
# if age < 12:
#     print('вы допущен')
# elif age <= 17:
#     print('вы проходите подростки')
# elif age < 50:
#     print('вы проходите взрослый')
# else:
#     print('вы проходите очень взрослый')
    #сделать калькулятор
    #запросить первое число
    #запросить оператор
    #запросить второе число
    #вывести результат
# num1 = int(input('первое'))
# op = input('оператор')
# num2 = int(input('второе'))
# if op == "+":
#         print(num1 + num2)
# elif op == '-':
#         print(num1 - num2)
# elif op == '*':
#         print(num1 * num2)
# elif op == '/':
#     if num2 == 0:
#         print('no')
#     else: 
#         print(num1 / num2)
chocolate_price=3
chips_price=2
product=input('какой продукт вы хотите ш или ч ')
if product=='ш':
    print('стоимость', chocolate_price)
    money=int(input('Вносите деньги '))
    if money < chocolate_price:
        print('денег нет')
    elif money == chocolate_price:
        print('заберите шоколадку')
    else:
        print(f'заберите товар и сдачу: {money-chocolate_price}')
elif product=='ч':
    print('стоимость', chips_price)
    money=int(input('Вносите деньги '))
    if money < chips_price:
            print('денег нет')
    elif money == chips_price:
            print('заберите чипсы')
    else:
        print(f'заберите товар и сдачу: {money-chips_price}')
else:
    print('такого продукта нет')    