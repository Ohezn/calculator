import os
import sys

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear()
    print('1 - RU')
    print('2 - ENG')
    print('0 - Exit')
    calcul = input('Choose a language:')

    if calcul == '0':
        break

    if calcul == '1':
        while True:
            clear()
            print('1 - сложение')
            print('2 - вычитание')
            print('3 - умножение')
            print('4 - деление')
            print('0 - выход')

            suma = input('\nВыберите действие:')

            if suma == '':
                continue

            if  suma == '1':
                clear()
                try:
                    num1 = float(input('Введите первое слагаемое:'))
                    num2 = float(input('Введите второе слагаемое:'))
                    result = num1 + num2
                    print('\nСумма:', result)
                except ValueError:
                    print('\nНеверный ввод')

                input('\nНажмите Enter чтобы вернуться в меню')

            elif suma == '2':
                clear()
                try:
                    num1 = float(input('Введите уменьшаемое:'))
                    num2 = float(input('Введите вычитаемое:'))
                    result = num1 - num2
                    print('\nРазность:', result)
                except ValueError:
                    clear()
                    print('Неверный ввод')

                input('\nНажмите Enter чтобы вернуться в меню')

            elif suma == '3':
                clear()
                try:
                    num1 = float(input('Введите первый множитель:'))
                    num2 = float(input('Введите второй множитель:'))
                    result = num1 * num2
                    print('\nПроизведение:', result)
                except ValueError:
                    clear()
                    print('Неверный ввод')

                input('\nНажмите Enter чтобы вернуться в меню')

            elif suma == '4':
                clear()
                try:
                    num1 = float(input('Введите делимое:'))
                    num2 = float(input('Введите делитель:'))
                    result = num1 / num2
                    print('\nЧастное:', result)
                except ZeroDivisionError:
                    clear()
                    print('\nНа ноль делить нельзя')
                except ValueError:
                    clear()
                    print('Неверный ввод')

                input('\nНажмите Enter чтобы вернуться в меню')

            elif suma == '0':
                clear()
                print('\nПрограмма завершена')
                sys.exit()

            else:
                clear()
                print('\nНеверный ввод')
                input('\nНажмите Enter чтобы вернуться в меню')

    elif calcul == '2':
        while True:
            clear()
            print('1 - addition')
            print('2 - subtraction')
            print('3 - multiplication')
            print('4 - division')
            print('0 - exit')

            suma = input('\nChoose an operation: ')

            if suma == '':
                continue

            if suma == '1':
                clear()
                try:
                    num1 = float(input('Enter the first addend: '))
                    num2 = float(input('Enter the second addend: '))
                    result = num1 + num2
                    print('\nSum:', result)
                except ValueError:
                    clear()
                    print('Invalid input')

                input('\nPress Enter to return to the menu')

            elif suma == '2':
                clear()
                try:
                    num1 = float(input('Enter the minuend: '))
                    num2 = float(input('Enter the subtrahend: '))
                    result = num1 - num2
                    print('\nDifference:', result)
                except ValueError:
                    clear()
                    print('Invalid input')

                input('\nPress Enter to return to the menu')

            elif suma == '3':
                clear()
                try:
                    num1 = float(input('Enter the first factor: '))
                    num2 = float(input('Enter the second factor: '))
                    result = num1 * num2
                    print('\nProduct:', result)
                except ValueError:
                    clear()
                    print('Invalid input')

                input('\nPress Enter to return to the menu')

            elif suma == '4':
                clear()
                try:
                    num1 = float(input('Enter the dividend: '))
                    num2 = float(input('Enter the divisor: '))
                    result = num1 / num2
                    print('\nQuotient:', result)
                except ZeroDivisionError:
                    clear()
                    print('\nYou cannot divide by zero')
                except ValueError:
                    clear()
                    print('Invalid input')

                input('\nPress Enter to return to the menu')

            elif suma == '0':
                clear()
                print('\nProgram terminated')
                sys.exit()

            else:
                clear()
                print('\nInvalid input')
                input('\nPress Enter to return to the menu')