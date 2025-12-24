# """
# def это функция в пайтоне
# имеет в себе очень важную роль
# функции пишется для  того чтобы занимимать мало место в коде
# и определенную логику проекта
# одну функцию мы можем использовать не сколько раз
# в разных местах проекта
# """
#
# a = 453
#
# def plus(a,b):
#     print("rusult",a+b)
#
#
#
# def minus(a,b):
#     if a == b:
#         print("да правильно")
#     else:
#         print("error")
# minus(3,3)
#
#
#
#
#
# def main(a, b, c):
#     if a == b:
#         print("right", c)
#     else:
#         print("error")
# main(4, 4, "follow")
"""
задание 2

используйте функцию 
температура воды
если меньше 0 минус вывод холодный
если больше 100 гр кипящий 
else пар 
использовать инт(инпут для ввода температуры напишите введите градус)

задание 3
программа для подсчета положительных чисел
создайте функцию count_positive 
которая спрашивает у пользователя 5 чисел и считает
сколько из них положительные число и их количество

задание 4

таблица умножение в внутри функции
используйте int(input)
показать таблицу как положено от 1 до 10
пример 
2*1=2
2*2=4

задание 5

программа для проверка пороля с 3 попытками 
если пользователь введет пороль до 3 выпалнен вход
если больше 3 попыток тогда количество попыток ограничено



"""

#
# password = input("введите пароль!")
# number = False
# char = False
# for chars in password:
#     if chars.isdigit():
#         number = True
#
#     if chars.isalpha():
#         char = True
# if len(password) >= 6 and number and char:
#     print("надежный пароль успешно")
# elif number == False:
#     print("нет чисел добавьте числа")
# elif char == False:
#     print("нет символов добавьте символы")
# else:
#     print("пароль слабый :  чтобы был надежный пароль должно быть больще 6 символов")
# #


# slovar = {}
# def vlad():
#     name = input("введите имя пользователя")
#     balance = int(input("введите счет"))
#     slovar["имя"] = name
#     slovar["баланс"] = balance
#     print("вы добавили счет")
# def po():
#     po = int(input("введите сумму пополнения"))
#     if po > 0:
#         slovar[ "баланс" ] = slovar["баланс"] + po
#         print("баланс пополнен.")
#         print("теперь ваш баланс",slovar["баланс"], " сомов")
#     else:
#         print("ошибка в пополнении")
# def mi():
#     i = int(input("введите сумму"))
#     if slovar["баланс"] >= i:
#         slovar["баланс"] = slovar["баланс"] - i
#         print(f"вы сняли '{i}' сумму. в балансе осталось: '{slovar["баланс"]}' сомов")
#     else:
#         print("у вас недостаточно средств")
# def pok():
#     print("ваш баланс:", slovar["баланс"])
# def menu():
#     while True:
#         print("меню действий выберите пункт")
#         print("1 - создать счет")
#         print("2 - пополнения счета")
#         print("3 - снять сумму")
#         print("4 - посмотреть баланс")
#         print("5 - выйти")
#         a = int(input("выберите действие"))
#         if a == 1:
#             vlad()
#         elif a == 2:
#             po()
#         elif a == 3:
#             mi()
#         elif a == 4:
#             pok()
#         elif a == 5:
#             print("вы вышли")
#             break
#         else:
#             print("ошибка в действиях")
# menu()
#

#
# biblioteka = []
# def dob():
#     a = input("напишите название книги:")
#     b = input("автор книги:")
#     kniga = {'название':a, 'автор':b}
#     biblioteka.append(kniga)
#     print("книга добавлена")
# def pros():
#     if not biblioteka:
#         print("список пуст")
#     else:
#         print("список ващих книг:")
#         for kniga in biblioteka:
#             for key, value in kniga.items():
#                print(f"{key} : {value}")
# def uda():
#     u = input("введите название книги:")
#     for kniga in biblioteka:
#         if kniga["название"] == u:
#             biblioteka.remove(kniga)
#             print(f"книга '{u}' удален.")
#     else:
#         print("такой книги нету в библиотеке")
# def poi():
#     p = input("поиск книги:")
#     for kniga in biblioteka:
#         if kniga["название"] == p:
#            print(f"книга которую вы искали: '{kniga["название"]}' - автор:'{kniga["автор"]}'")
#         else:
#            print("книга не найдена")
# def menu():
#     while True:
#         print("  МЕНЮ БИБЛИОТЕКИ")
#         print("1 - добавление новой книги:")
#         print("2 -  просмотр имеющизся книг:")
#         print("3 - удаление книги:")
#         print("4 - поиск книги:")
#         print("5 - выход из библиотеки")
#         i = int(input("выберите пункт:"))
#         if i == 1:
#             dob()
#         elif i == 2:
#             pros()
#         elif i == 3:
#             uda()
#         elif i == 4:
#             poi()
#         elif i == 5:
#             print("вы вышли из библиотеки.")
#             break
# menu()
# #
# def add_book(library):
#     title = input("Enter book title: ")
#     author = input("Enter author: ")
#     book = {"title": title, "author": author}
#     library.append(book)
#     print("Book added")
# def show_books(library):
#     print("List of books:")
#     i = 0
#     while i < 1:
#         if library == []:
#             print("The library is empty.")
#         i = i + 1
#     number = 1
#     for book in library:
#         print(number, ".", book["title"], "-", book["author"])
#         number = number + 1
# def delete_book(library):
#     title = input("Enter the title of the book to delete: ")
#     i = 0
#     while i < len(library):
#         if library[i]["title"] == title:
#             library.pop(i)
#             print("Book deleted")
#         i = i + 1
#     print("Book not found!")
# def search_book(library):
#     title = input("Enter the title of the book to search: ")
#     i = 0
#     while i < len(library):
#         if library[i]["title"] == title:
#             print("Author:", library[i]["author"])
#         i = i + 1
#     print("Book not found")
# def show_count(library):
#     count = 0
#     for a in library:
#         count = count + 1
#     print("Total books:", count)
# def menu():
#     library = []
#     while True:
#         print()
#         print("--- Electronic Library ---")
#         print("1 - Add book")
#         print("2 - Show all books")
#         print("3 - Delete book")
#         print("4 - Search book")
#         print("5 - Total books")
#         print("6 - Exit")
#         choice = input("Choose an option: ")
#         if choice == "1":
#             add_book(library)
#         elif choice == "2":
#             show_books(library)
#         elif choice == "3":
#             delete_book(library)
#         elif choice == "4":
#             search_book(library)
#         elif choice == "5":
#             show_count(library)
#         elif choice == "6":
#             print("Goodbye")
#             break
#         else:
#             print("Invalid choice")
# menu()
#
# #dict = {}
# def bank(n,b,m):
#    while True:
#         print("добро пожаловать!!!")
#         print("1 создать счет")
#         print(" 2 пополнить баланс")
#         print(" 3 снять деньги")
#         print(" 4 показать счет")
#         a = int(input("выберите услугу от 1 до 4"))
#     if a == "1":
#         h = input("введите имя")
#         n = input("введите сумму")
#         dict[h]=n
#         print()
#     elif a == "2":
#         b = input("напишите сумму которую хотите пополнить")
#         print("успешно пополнено")
#         print()
#     elif a == "3":
#         m = input("введите сумму хотите снять")
#         print("успешно снято")
#         print()
#     elif a == "4":
#         print("на вашем балансе",n +b +m)
#         print()
# bank(0,0,0)

"""
🧾 Описание программы "Учёт покупок"

Эта программа помогает пользователю вести список своих покупок — добавлять товары, смотреть список, удалять и считать общую сумму.
Программа полностью работает через консоль (ввод с клавиатуры и вывод текста).

⚙️ Как устроена программа
1️⃣ Функция добавить_покупку(список)

Что делает:
— спрашивает у пользователя название товара и цену;
— сохраняет данные в виде словаря { "товар": "...", "цена": ... };
— добавляет этот словарь в общий список покупок.

Пример:

Введите название товара: хлеб  
Введите цену: 50  
✅ Покупка добавлена!

2️⃣ Функция показать_список(список)

Что делает:
— если список пуст — пишет, что покупок нет;
— иначе выводит все покупки с номерами.

Пример:

1. хлеб - 50 руб.  
2. молоко - 80 руб.

3️⃣ Функция удалить_покупку(список)

Что делает:
— сначала показывает весь список покупок;
— просит пользователя ввести номер, какую покупку удалить;
— удаляет выбранный элемент из списка.

Пример:

Введите номер покупки для удаления: 2  
❌ Удалено: молоко

4️⃣ Функция общая_сумма(список)

Что делает:
— считает сумму всех цен и выводит её на экран.

Пример:

💰 Общая сумма: 130 руб.

5️⃣ Функция главное_меню()

Что делает:
— это «сердце» программы, которое запускает всё остальное;
— показывает меню действий:

1 - добавить покупку  
2 - показать список  
3 - удалить покупку  
4 - посчитать общую сумму  
5 - выйти


— пока пользователь не выберет “5”, программа повторяется в цикле while True.

🔁 Как работает весь процесс

Запускается главное_меню().

Пользователь выбирает пункт меню (1–5).

Программа выполняет нужную функцию.

После этого снова возвращается к меню.

Когда пользователь вводит “5” — программа завершает работу.


"""
#
# a = []
# def add_product():
#
#     nameProduct = input("введите название товара для добавление")
#     priceProduct = int(input("введите цену товара для добавление"))
#     dictproduct = {"nameProduct": nameProduct, "priceProduct": priceProduct}
#     a.append(dictproduct)
#     print(f"успешно добавлен{a}")
# def listPorduct():
#
#     if not a:
#         print("список пуст")
#     else:
#         print(f"ваш список{a}")
#
# def delte_product():
#     print("список продуктов", a)
#     if not a:
#         return
#     number = int(input("введите номер для удаление"))
#     if 1 <= number <= len(a):
#         delete = a.pop(number-1)
#         print(f"удалено {delete['procut']}")
#     else:
#         print("номер продукта не найдено")
#
#
# def menu():
#     while True:
#         print("1 добавление продукта")
#         print("2 - показать список ")
#         print("3 - удалить товар по номеру")
#         a = input("выберите один из варинтов в главном меню")
#
#         if a == "1":
#             add_product()
#
#         elif a == "2":
#             listPorduct()
#
#         elif a == "3":
#             delte_product()
# menu()
#


def add_purchase(purchase_list):
    item = input("Enter item name: ")
    price = int(input("Enter price: "))
    purchase = {"item": item, "price": price}
    purchase_list.append(purchase)
    print("Purchase added!")
def show_list(purchase_list):
    if not purchase_list:
        print("The shopping list is empty.")
    else:
        i = 0
        while i < (purchase_list):
            purchase = purchase_list[i]
            print((i + 1) + "." + purchase["item"] + "-" + (purchase["price"]) + "som")
            i += 1
def remove_purchase(purchase_list):
    show_list(purchase_list)
    if purchase_list:
        number = int(input("Enter the number of the purchase to remove: "))
        if 1 <= number <=(purchase_list):
            removed = purchase_list.pop(number - 1)
            print("Removed: " + removed["item"])
        else:
            print("Invalid number!")
def total_sum(purchase_list):
    total = 0
    i = 0
    while i < (purchase_list):
        total += purchase_list["price"]
        i += 1
    print("Total sum: " +  + "som")
def main_menu():
    shopping_list = []
    while True:
        print("--- Choose an action ---")
        print("1 - Add a purchase")
        print("2 - Show shopping list")
        print("3 - Remove a purchase")
        print("4 - Calculate total sum")
        print("5 - Exit")
        choice = input("Your choice: ")
        if choice == "1":
            add_purchase(shopping_list)
        elif choice == "2":
            show_list(shopping_list)
        elif choice == "3":
            remove_purchase(shopping_list)
        elif choice == "4":
            total_sum(shopping_list)
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid input. Please choose from 1 to 5.")

main_menu()





