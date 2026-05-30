#условия и ветвление
# age = 5
# if age>=6:
#     print('вы прошли')
# else:
#     print('вы не прошли')
# print(age)
# password=input('пароль: ')
# password_check=input('пароль: ')
# if password==password_check:
#     print('вы зарегистрированы')
# else:
#     print('пароли не совпали')
#Вложеные условия
age=int(input('ваш возраст: '))
if age<12:
    print('вы не проходите')
else:
    if age<= 17:
        print('вы проходите, ваша группа подростк')
    else:
        print('вы проходите, ваша группа взрослые')

