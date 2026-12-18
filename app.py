def main():
    tasks = [
        "Создать репозиторий",
        "Загрузить файлы",
        "Создать три ветви",
        "Выполнить fork внешнего проекта",
    ]

    print("План практической работы № 5:")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")


if __name__ == "__main__":
    main()
