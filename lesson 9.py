# book={'Название':'капитанская дочка', 
#       'автор': 'пушкин'}
# print(book)
# print(book['автор'])
# book['год']=1480
# print(book)
# print(type(book))
# grades={1:'плохо',
#         5:'хорошо'}
# ugr=int(input('оценка '))
# print(grades[ugr])

# del grades[1]
# print(grades)
book={'Название':'капитанская дочка', 
       'автор': 'пушкин', "год": '1234'}
# del book['год']
# book['хобби']='хобихорсинг'

# book2={'Название':'капитанская дочка', 
#        'автор': 'пушкин', 'хобби':'хобихорсинг' }
# book.update(book2)
# book3 = book2 | book
# print(book)
# keys=list(book.keys())
# print(keys)
# if 'хобби' in keys:
#     print(book('хобби'))
# for ik in keys:
#     print(keys)
# items =list(book.items())
# print(items)
# for item in items:
#     print(items)
# for key,value in book,items():
#     print(f'ключ {key}, значение {value}')
game = {'name': 'roblox', 'hero':'boy'}
usrinfo={'login':'supergay','password':'2281488', 'money':123454}
usrinfo['age']=13
del usrinfo['money']
info = game | usrinfo
print(info)
for key,value in info.items():
    print(f'ключ {key}, значение {value}')
    