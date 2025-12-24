#####   Murastoo   /   Nasledovanie


# class Animal:
#     def __init__(self, voice, organs, colors, ves,):
#         self.voice = voice
#         self.organs = organs
#         self.colors = colors
#         self.ves = ves
#     def Animal_voice(self):
#         return "голос"
#     def move(self):
#         return "начать движение"
#     def slip(self):
#         return "спать"
#
# class Dog(Animal):
#     def __init__(self ,voice, organs, colors, ves, name_dog,poroda, gender):
#         self.voice = voice
#         self.organs = organs
#         self.colors = colors
#         self.ves = ves
#         self.name_dog = name_dog
#         self.poroda = poroda
#         self.gender = gender
#
#     def dog_voice(self):
#         return f"{self.voice}"
#     def move_dog(self):
#         return f"start moveing{self.name_dog}"
#     def slip_dog(self):
#         return "спать"
#
#
# dog = Dog("gaf - gaf", "brain", "black",
#           "8кг",
#           " Rex",
#           "Avcharka",
#           "man")
# print(dog.dog_voice())
# print(dog.move_dog())

"""
мини задача

деф колдонуп ичине переменный секреттный сан

секреттный санга инпутка берилген сан барабар болуш керек ошондо
туура деп чыксын  эгер сан туура эмес болсо кайра сураш керек
эгерде сан туура эмес болсо сиз жазган сан туура эмес
 деп кайра инпут сурайт  туура болсо циклды токтотуп
  туура таптыныз деп чыксын



# """
#
# class Baseclass:
#
#     def sort(self):
#         return "полиморфизм"
# class Main(Baseclass):
#     def sort(self):
#         return "второй полоиморфизм"
#
#
# freame = Baseclass()
# freame2 = Main()
# print(freame.sort())
# print(freame2.sort())



#      Объектно-ориентированное программирование (ООП)

#  принципы ооп
##  1  Инкапсуляция
#  2 Наследование Мурастоо
#  3 Полиморфизм
#  4 Абстракция
#
# class Users:
#     def __init__(self, name , surname, age, gender):
#         self.__name = name
#         self.__surname = surname
#         self.__age = age
#         self.__gender = gender
#     def move(self):
#         return "person staring moveing"
#
#     def person_slip(self):
#         return "person on time clip"
#
# class  User(Users):
#     def __init__(self, name, surname, age, gender):
#         self.__name = name
#         self.__surname = surname
#         self.__age = age
#         self.__gender = gender
#
#     def move(self):
#         return "person staring moveing"
#
#     def person_slip(self):
#         return "person on time clip"



#
# class Pets:
#     def start(self):
#         return "Dog voice"
#
# class Animal:
#     def start(self):
#         return "Cat voice"
#
#
#
# main1 = Pets()
# main2 = Animal()
# print(main1.start())
# print(main2.start())
#

"""
task 2
class Цирк
используйте все 3 принципа ооп 
в каждом классе в конце вывести все определенные данные косаемые классов 



"""

#
# class CHYRk:
#     def __init__(self, name, yers):
#         self.name = name
#         self.__yers = yers
#     def set_yers(self, value):
#         self.__yers = value
#     def get_yers(self):
#         return self.__yers
#     def info(self):
#         return (f"Name: {self.name}\n"
#                 f" Yers: {self.get_yers()}\n")
# class Tiger(CHYRk):
#     def __init__(self, name, yers,color):
#         super().__init__(name, yers)
#         self.__color = color
#     def set_color(self, value):
#         self.__color = value
#     def get_color(self):
#         return self.__color
#     def info(self):
#         return (f"Name: {self.name}\n"
#                 f"Age: {self.get_yers()}\n"
#                 f"Color: {self.get_color()}")
# class Medwedor2:
#     def sound(self):
#         return "kr kr kr kr rk kr kr"
# class Medwedor(CHYRk):
#     def __init__(self, name, yers, color):
#         super().__init__(name, yers)
#         self.__color = color
#     def set_color(self, value):
#         self.__color = value
#     def get_color(self):
#         return self.__color
#     def info(self):
#         return (f"Name: {self.name}\n"
#                 f"Age: {self.get_yers()}\n"
#                 f"Color: {self.get_color()}")
# class Tiger2:
#     def sound(self):
#         return "xr xr xr xr xr xr"
# main1 = CHYRk("bubu",2)
# print(main1.info())
# print()
# main2 = Tiger("bobik",16,"yellow")
# print(main2.info())
# main4 = Tiger2()
# print(main4.sound())
# print()
# main3 = Medwedor("bop",17,"black")
# print(main3.info())
# main5 = Medwedor2()
# print(main5.sound())
#
#
#
# class Цирк:
#     def __init__(self, инкапсюлация, наследование, полиморфизм):
#         self.__инкапсюлация = инкапсюлация
#         self.__наследование = наследование
#         self.__полиморфизм = полиморфизм
#
#     def info(self):
#         return 'Определение косаемо классов: '
#
# class Инкапсюлация(Цирк):
#     def info(self):
#         return 'Инкапсюлация: это публичные,защищенные, приватные атрибуты экземпляра'
#
# class Наследование(Цирк):
#     def info(self):
#         return 'Наследование это когда дочерний класс наследует атрибуты и экземпляры у наследуемого класса'
#
# class Полиморфизм(Цирк):
#     def info(self):
#         return 'полиморфизм - это возможность работать с совершенно разными объектами'
#
# a1 = [Цирк('инкапсюлация', 'наследование', 'полиморфизм'), Инкапсюлация('инкапсюлация', 'наследование', 'полиморфизм'), Наследование('инкапсюлация', 'наследование', 'полиморфизм'), Полиморфизм('инкапсюлация', 'наследование', 'полиморфизм')]
# for i in a1:
#     print(i.info())

