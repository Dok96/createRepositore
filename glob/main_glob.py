from def_global import set_func, reset_func,invers_func
from globals import fault_active

while True:
    # Проверка ввода логического значения
    answer = input("Введите 'да' или 'нет' или 3: ").lower().strip()

    if answer in ['да', 'д', 'yes', 'y', 'true', '1']:
        bool_value = True
    elif answer in ['нет', 'н', 'no', 'n', 'false', '0']:
        bool_value = False
    elif answer in ['3']:
        fault_active = False


    else:
        print("Неверный ввод!")

    print(f'До функций: fault_active:{fault_active}')

    # if   bool_value:
    #     fault_active=set_func(bool_value)
    #     print(f'fault_active:{fault_active}')
    #
    # if fault_active:
    #     fault_active = reset_func(fault_active)
    #     print(f'fault_active:{fault_active}')

    if answer == '3':
        fault_active=invers_func(fault_active)
    print(f'fault_active:{fault_active}')

