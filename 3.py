phone_book = {
    "Иван": "+7 900 111-22-33",
    "Мария": "+7 900 444-55-66",
    "Пётр": "+7 900 777-88-99",
}

while True:
    print()
    print("Меню:")
    print("1 - показать все контакты")
    print("2 - добавить контакт")
    print("3 - удалить контакт")
    print("4 - выйти")
    choice = input("Выберите действие: ")

    if choice == "1":
        if not phone_book:
            print("Телефонная книга пуста")
        for name, phone in phone_book.items():
            print(f"{name}: {phone}")

    elif choice == "2":
        name = input("Введите имя: ")
        if name in phone_book:
            print("Контакт с подобным именем уже есть")
        else:
            phone = input("Введите телефон: ")
            phone_book[name] = phone
            print(f"Контакт {name} добавлен")

    elif choice == "3":
        name = input("Введите имя: ")
        if name in phone_book:
            del phone_book[name]
            print(f"Контакт {name} удалён")
        else:
            print("Такого контакта не существует")

    elif choice == "4":
        exit()

    else:
        print("Нет такого пункта меню, попробуйте ещё раз")
