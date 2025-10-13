
while True:
    try:
        # Ввод типа дефекта
        fault_type_input = int(input("Введите номер дефекта (1-6): "))
        if fault_type_input < 1 or fault_type_input > 6:
            print("Ошибка! Номер дефекта должен быть от 1 до 6.")
            continue

        # Преобразование номера дефекта в текстовое описание
        FAULT_TYPES = {
            1: "Lump",
            2: "Neckdown",
            3: "Lump and underexposed",
            4: "Neckdown and underexposed",
            5: "No optical power",
            6: "Device error"
        }
        fault_type = FAULT_TYPES.get(fault_type_input, "Unknown fault")

        # Ввод логического значения
        answer = input("Введите 'да' или 'нет': ").lower().strip()
        if answer in ['да', 'д', 'yes', 'y', 'true', '1']:
            bool_value = True
        elif answer in ['нет', 'н', 'no', 'n', 'false', '0']:
            bool_value = False
        else:
            print("Неверный ввод!")
            continue

        # Логирование введенных данных
        print(f"Логическое значение: {bool_value}")
        print(f"Тип дефекта: {fault_type}")



    except ValueError:
        print("Ошибка! Введите корректное целое число.")

