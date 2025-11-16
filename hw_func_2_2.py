"""Задания на функции в Python.
     Задание №2. Имитация ООП.
       Используя функции и в целом функциональный подход реализовать ООП подход без использования синтаксиса классов, 
       т.е. реализовать атрибуты и методы, Public/Protected/Private области, осуществить принципы ООП: наследование, инкапсуляция, полиморфизм и т.д. и т.п..

    Решение с использованием димнамческого создания класса. Создаётся именно класс, но без использования ключевого слова class.
"""

import time #для расчета пройденного пути

def create_vehicle(iv_brand, iv_speed=1):
    brand = iv_brand
    speed = iv_speed
 
    time_start = ''
    time_stop = ''

    def get_brand():
        return brand
    
    def set_brand(iv_new_brand):
        nonlocal brand
        brand = iv_new_brand

    def get_speed():
        return speed
    
    def set_speed(iv_new_speed):
        nonlocal speed
        speed = iv_new_speed

    def get_value(iv_attr_name):
        match iv_attr_name:
            case 'speed':
                return get_speed()
            case 'brand':
                return get_brand()
            
    def set_value(iv_attr_name, iv_new_value):
        match iv_attr_name:
            case 'speed':
                set_speed(iv_new_value)
            case 'brand':
                set_brand(iv_new_value)

    def start(iv_speed=0):
        nonlocal time_start
        nonlocal speed

        if iv_speed != 0:
            speed = iv_speed
        
        time_start = time.time()
        return "Я пришёл в движение."
    
    def stop():
        nonlocal time_start
        nonlocal time_stop
        time_stop = time.time()
        distance = ( time_stop - time_start ) * speed
        del time_start
        del time_stop
        
        return (f"Я остановился. Мы проехали {round(distance)} метр(а)(ов).")
    
    return type(
        'Vehicle_Class',
        (),
        {
#           Атрибуты      
            'speed': speed,
            'brand': brand,
#           Методы
            'start': start,
            'stop': stop,
            'get_value': get_value,
            'set_value': set_value
        }
    )


# Создаем экземпляр класса
vehicle_object = create_vehicle("Blücher", iv_speed = 1)

print(type(vehicle_object))

# Доступ к атрибуту 'brand'
print(vehicle_object.brand)

# Изменение атрибута 'brand'
vehicle_object.brand = "Сапсан" 
print(vehicle_object.brand)

# Вызываем метод 'start'
print(vehicle_object.start())

time.sleep(2)

print(vehicle_object.stop())