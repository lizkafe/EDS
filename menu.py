from sig import sig_making, sig_checking
from ec_data import q
import random
def menu():
    while True:
        action = str(input("Выберите действие:\n 1 - Сформировать ЭЦП\n 2 - Проверить ЭЦП\n 3 - Остановить программу\n Ваш выбор: "))

        if action == '1':
            message_file = str(input("Введите название файла с текстом, для которого необходимо сформировать ЭЦП: "))
            action1 = str(input('Выберите действие с ключом:\n 1 - Ввести ключ подписи самостоятельно\n 2 - Сгенерировать ключ подписи\n Ваш выбор: '))
            
            if action1 == '1':
                d = int(input(f'Введите целое число от 0 до {q}: '))

            if action1 == '2':
                d = random.randint(1, q-1)
                print(f'Сгененированный ключ подписи: {d}')    

            sig_making(message_file, d)

        if action == '2':
            sig_file = str(input("Введите название файла с ЭЦП для проверки: "))
            message_file = str(input("Введите название файла с текстом, для которого необходимо проверить ЭЦП: "))
            x = int(input("Введите координату x ключа проверки подписи: "))
            y = int(input("Введите координату y ключа проверки подписи: "))
            Q = tuple((x, y))

            sig_checking(sig_file, message_file, Q)

        if action == '3':
            break    
menu()            