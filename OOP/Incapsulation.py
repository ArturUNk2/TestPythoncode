#   ИНПАКСУЛЯЦИЯ  ООП
class Car:
    def __init__(self, model , year, color):
        self.__model = model
        self.__year = year
        self.__color = color


    def get(self):
        return f"маалымат алынды  {self.__model}"
    def get1(self):
        return f"2 маалымат алынды  {self.__color}"


    def set(self, new_model):
        self.__model = new_model
        return f"новая модель обнавлен  {self.__model}"


car = Car("BMW",2020,"black")
print(car.get())
print(car.get1())
print(car.set("Mers"))

