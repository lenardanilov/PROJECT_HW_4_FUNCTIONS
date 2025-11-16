"""Задания на функции в Python.
     Задание №1. Обработка текста.
       Функция разбивает пробелами текст на необходимое количество слов различной длины
       и к каждому получившемуся слову применяет полученные действия. К первому слову – первое действие, 
       ко второму слову – второе действие и т.д., к седьмому слову – первое действие.
"""

import random 
import string 
#Импортирую пакет 're' для использования регульярного выражения при замене всех цифр на слово 'Python'
#import re

def separate_text_by_space(text_in, words_count):
    text_sep = ''
    text_len = len(text_in)

    if text_len == 3:
        indexes = [(0),(1),(2)]
    else:
#       разбивка текста на слова различной длины:
#       слова определяются индексами символов в исходном тексте - индекс первого и последнего символа слова
#       индекс первого символа первого слова = 0
#       индекс последнего символа последнего слова равен количеству символов в тексе минус 1
#       для определения индексов первых символов остальных слов использую метод random.sample(population, k)
#       где population - диапазон индексов текста минус 2 (первый и последний)
#         k - требуемое количество слов - 1
        indexes = [0]+sorted(random.sample(range(1, text_len), words_count-1))+[text_len]

    first_letter_ind = 0
    last_letter_ind = 0

    for ind in indexes:
        if ind == 0:
            first_letter_ind = ind
        else:
            last_letter_ind = ind
              
            if text_sep == '':
                text_sep = text_in[first_letter_ind:last_letter_ind]
            else:
                text_sep = text_sep + ' ' + text_in[first_letter_ind:last_letter_ind]
            
            first_letter_ind = last_letter_ind
    
    print('Текст разбитый на слова:')
    print(text_sep)
    return text_sep

def replace_text(text_in, words_count, actions):
    word_actions = actions

    def apply_action(word, action_ind):
        new_word = ''
        action = word_actions[action_ind]

        match action:
            case 'upper':      #сделать все буквы заглавными
                new_word = word.upper( )
            case 'reverse':    #слово в обратном порядке
                new_word = word[::-1]
            case 'double':     #продублировать слово (станет слово + это же слово)
                new_word = word + word
            case 'del_digits': #удалить из слова цифры
                #for digit in string.digits:
                #    word = word.replace(digit,'')           
                #new_word = word

                new_word = "".join(word[i] for i in list(filter(lambda x: word[x] not in string.digits, range(len(word)))))
            case 'del_even':   #удалить каждый чётный символ
                #for i in range(len(word)):
                #    if (i+1) % 2 != 0:
                #        new_word = new_word + word[i]

                new_word = "".join(word[i] for i in list(filter(lambda x: x % 2 == 0, range(len(word)))))
            case 'replace':    #заменить каждую цифру слова на “Python”
                for digit in string.digits:
                    word = word.replace(digit,'Python')
                new_word = word
            
#               комментирую в виду использования сторонней библиотеки re            
                #new_word = re.sub ('[0-9]', 'Python', word)
    
        return new_word

    text_len = len(text_in)

    if text_len == 0:
        print('Ошибка: текст не задан')
        return
    if words_count == 0:
        print('Ошибка: количество слов не задано')
        return
    if text_len < words_count:
        print('Ошибка: количестов слов не может быть больше количества букв в тексте')
        return
    if len(word_actions) == 0:
        print('Ошибка: действия не заданы')
        return

#   Допустимые действия
    allowed_actions = {'upper', 'reverse', 'double', 'del_digits', 'del_even', 'replace'}

    if set(word_actions) != allowed_actions:
        print('Ошибка: передан не корректный список операций')
        return

    text_sep = ''
    text_out = ''

    if words_count == 1:
        text_sep = text_in
    elif text_len == words_count:
#       ставлю пробел после каждого символа в тексте
        text_sep = ' '.join([text_in[i] for i in range(len(text_in))])
    else:
#       вызов функции для разбивки текста на слова пробелами
        text_sep = separate_text_by_space(text_in, words_count)

#   цикл по полученным словам
    #ind = 0
    #for word in text_sep.split():
    #    word = apply_action(word,ind % 6)
    #    
    #    if text_out == '':
    #        text_out = word
    #    else:
    #        text_out = text_out + ' ' + word
    #
    #    ind += 1
    
    text_sep_list = text_sep.split( )
    text_out = ' '.join(list(map(lambda x: apply_action(text_sep_list[x],x % 6), range(len(text_sep_list)))))

    return text_out

n = 1000
n_word = 10
actions = ('upper', 'reverse', 'double', 'del_digits', 'del_even', 'replace') 
text = ''.join([random.choice(string.ascii_letters + string.digits) for i in range(n)])

text = replace_text(text, n_word, actions)
print('Изменённый текст:')
print(text)








