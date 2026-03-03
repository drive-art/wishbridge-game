import argparse
import random

def guess_the_number():
    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Угадайте число от 1 до 100: "))
            attempts += 1

            if guess < number:
                print("Загаданное число больше.")
            elif guess > number:
                print("Загаданное число меньше.")
            else:
                print(f"Поздравляем! Вы угадали число {number} за {attempts} попыток.")
                break
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите целое число.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Угадай число")
    parser.add_argument("-a", "--attempts", type=int, help="Количество попыток")
    args = parser.parse_args()

    if args.attempts:
        guess_the_number()
    else:
        guess_the_number()