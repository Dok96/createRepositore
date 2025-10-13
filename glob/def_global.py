import time
from globals import fault_active  # Импортируем глобальную переменную

def set_func():
    time.sleep(2)
    # print(f'{fault_active}')
    return True


def reset_func():
    time.sleep(2)
    fault_active = False
    # print(f'{fault_active}')
    return False


