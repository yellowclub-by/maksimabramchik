name1 = 'Семен'
name2 = 'Антон'
namе3 = 'Айгуль'
name4 = 'Куралай'
name5 = 'Нурсултан'
name6 = 'Бакытжан'


name_1st = ['Семен', 'Нурсултан', 'Раис', 'Айгуль', 'Куралай', 'Бакытжан']
print(type(name_1st))

print(list(name2))

print(name_1st[0])
print(name_1st[-1])
print(name_1st[0:3])
print(name_1st[3::2])

# names = 'Семен, Нурсултан, Антон, Айгуль, Куралай, Бакытжан'
# print(names.split(', '))
# info = 'name surname year 375333784041'
# print(info.split(' '))
# info = info.split(' ')
# name = info[0]
# print(name)
item = input('предмет, имя , количество баллов')
item = item.split(",")
print(item[0])
print(item[1])
print(item[2])
a, b ,c = ["dfndgdgndn", 6, 7]
print(a)
print(b)
print(c)

info = ["предмет, имя, количество баллов"]
subj, name, grade = info