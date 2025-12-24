#   args , kwargs

# def main(*args):
#     print("hello world", args)
# main(3, "fvf", 3,5,"ef af,efawef", "adgarsg")
#
#
# def calculate(*args):
#     total = 0
#     for mean in args:
#         total += mean
#     print(f"totalPrice {total}")
# calculate(3232 , 332)

"""
задание 2
с использованием args  
логика должна работать  когда мы даем переменные числа нужно найти из них
максимальное число 
и показать его написать найдено максимальное число .


"""

#
# def max_number(*numbers):
#     max_num = numbers[0]
#     for number in numbers:
#         if number > max_num:
#             max_num = number
#             print("big number:", max_num)
#         else:
#             print("not big number:")
#
#
# max_number(1, 2, 3, 4, 5)
# def max_number(*numbers):
#     max_num = numbers[0]
#     for number in numbers:
#         if number > max_num:
#             max_num = number
#             print("big number:", max_num)
#
#
# max_number(22, 76, 44)

""" 
практическое задание с args  уровень сложности  средний

используйте args в функции чтобы показать количество четных чисел

на это задание дедлайн  до 14:00

задание 2
так же использовать args и тут надо показать количество 
положительных и отрецательных чисел

задание должно быть выполнен до 14:15

задание 3

очень легкий показать 
четные отдельно и не четные отдельно 

    задание 4
    
    использовать args посчитать длину строки сколько букв 
     и за одно показать и длину какая страка самая длинная от других
# """
# def culculate(*args):
#     total = 0
#     for g in args:
#         if g % 2 == 0:
#             total += 1
#     print(f"количество четных - {total}")
# culculate(3,6,5,2,8)
#
# def calculate(*args):
#     total1 = 0
#     total2 = 0
#     for item in args:
#         if item < 0:
#             total1 += 1
#
#         elif item > 0:
#             total2 += 1
#     print(f"количество отрецательных{total1}")
#     print(f"количество положительных{total2}")
# calculate(3, 4,6,-1, -5)
#
# def calculate(*args):
#     a = []
#     b = []
#     for i in args:
#
#         if i % 2 == 0:
#             a.append(i)
#         else:
#             b.append(i)
#     print(f"четные числа{a}")
#     print(f"не четные числа{b}")
# calculate(3,5,7,99,7,3,3, 2)
#
# def calculate(*args):
#     string = ""
#
#     for i in args:
#         far = len(i)
#
#     print("самая длинная", i)
#
# calculate("apple", "orange", "banana", "chair", "fdafajgnrjgn")
#


#
# def bb(*args):
#     w = ""
#     print(len(args))
#     for i in args:
#         r = len(i)
#         print("длина символов")
#         print(f"Строка: '{i}' — длина {r} символов")
#         if len(i) > len(w):
#             w = i
#     print("")
#     print("самая длиная")
#     print(f"'{w}' — длина {len(w)} символов")
# bb("apple","яблоко","груша","вишня")


