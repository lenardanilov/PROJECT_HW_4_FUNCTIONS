"""Задания на функции в Python.
     Задание №2. Имитация ООП.
       Используя функции и в целом функциональный подход реализовать ООП подход без использования синтаксиса классов, 
       т.е. реализовать атрибуты и методы, Public/Protected/Private области, осуществить принципы ООП: наследование, инкапсуляция, полиморфизм и т.д. и т.п..
"""

import time #для расчета пройденного пути

#  Класс Vehicle: (транспортное средство)
#    атрибуты класса:
#      serial_number (серийный номер)
#      brand         (марка)
#    методы класса:
#      constructor( iv_brand, iv_speed ) - создание экземпляра класса, присвоение начальных значений. iv_speed = скорость в м/с
#      start( iv_speed ) - приводим в движение наше тп с указанной скоростью в м/с
#      stop() - останавливаем наше тп 

def create_vehicle(iv_brand, iv_speed=1):
#   переменные фукнкции как атрибуты класса

    brand = iv_brand
    speed = iv_speed

#   Атрибуты без доступа - аналог PRIVATE 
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

#   Возвращаем словарь, содержащий методы и атрибуты
    return {
        # Атрибуты      
        'speed': speed,
        # Методы
        'start': start,
        'stop': stop,
        'get_value': get_value,
        'set_value': set_value
    }

# Наследник класса Vehicle - Plane
def create_plane(iv_brand, iv_speed=1):
#   Создаем базовый объект Vehicle
    vehicle = create_vehicle(iv_brand, iv_speed)
    
#   дублирую приватные атрибуты родителя
#   не нашёл способа сделать их PROTECTED, т.е. доступными для дочерних "классов" 
    time_start = ''
    time_stop = ''

#   Добавляем специфичные для Plane методы    
#   Новый метод fly
    def fly():
        return("А точнее - я полетел !")
    
#   Новый метод do_forsage
    def do_forsage():
        vehicle['speed'] = 700

#   Переопределяем метод start
    def start(iv_speed=0):
        nonlocal time_start
        time_start = time.time()
#       Вызов родительского метода start( )  ( super->start() )
        result = vehicle['start'](iv_speed)
#       Расширение родительской логики
        result += fly()
        return result
    
#   Переопределяем метод stop
    def stop():
        nonlocal time_start
        nonlocal time_stop
        time_stop = time.time()
        distance = ( time_stop - time_start ) * vehicle['speed']
        del time_start
        del time_stop
        
        return (f"Я приземлился. Мы пролетели {round(distance)} метр(а)(ов).")
    
    
    return {
#       Унаследованные методы    
        'get_value': vehicle['get_value'],
        'set_value': vehicle['set_value'],
#       Переопределённые методы
        'start': start,
        'stop': stop,
#        Специфичные методы
        'do_forsage': do_forsage
    }


# Создаем экземпляр класса
vehicle = create_vehicle(iv_brand = "Blücher", iv_speed = 1)  # Blücher - первый в мире паровоз
plane   = create_plane(iv_brand = "Flyer-1", iv_speed = 10)   # Flyer-1 - первый самолёт

# Доступ к атрибуту 'brand'
print(f"Поезд:{vehicle['get_value']('brand')}")
print(f"Самолёт:{plane['get_value']('brand')}")

# Изменение атрибута 'brand'
vehicle['set_value']('brand',"Сапсан") 
print(f"Поезд:{vehicle['get_value']('brand')}")

plane['set_value']('brand',"СУ-37") 
print(f"Самолёт:{plane['get_value']('brand')}")

# Вызываем метод 'start'
print(f"Поезд:{vehicle['start']()}")
print(f"Самолёт:{plane['start']()}")

# Вызов метода do_forsage определённого в дочернем классе
plane['do_forsage']()

time.sleep(2)

print(f"Поезд:{vehicle['stop']()}")
print(f"Самолёт:{plane['stop']()}")