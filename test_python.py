
# def main(**kwargs):
#     print(kwargs.keys())
#     print(kwargs.values())
# main(name="Ulan", age=21, city="Bishkek")



###   try except  каталар менен иштоо
#
#
# try:
#     list = 10
#     print(list/10)
#
#
# except NameError:
#     print("print ичинде переменный туура эмес жазылган")
# except ZeroDivisionError:
#     print(" 10 не делиться на 0  ошибка надо ввести подобаяющие значение ")
# except :
#     print("ошибка ")
#

class Animal:
    def make(self):
        return "all animal in the world"

    
class Dog(Animal):
    def make(self):
        return "gaf это отдельное функция которая используется в разными значениями"



any = Animal()
any2 = Dog()
print(any.make())
print(any2.make())








