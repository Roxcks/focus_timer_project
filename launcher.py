import logging
import subprocess
import sys
import webbrowser

def show_menu():
    print("Что делаем?")
    print("  1 — Работаю")
    print("  2 — Учусь")
    print("  3 — Отдыхаю")
    print("  0 — Выход")

def mode_work():
    print("Режим: Работаю")
    run_app(["notepad"])
    run_timer_process(25, "Работа")

def mode_study():
    print("Режим: Учусь")
    webbrowser.open("https://docs.python.org/3/")
    run_timer_process(50, "Учёба")

def mode_rest():
    print("Режим: Отдыхаю")
    webbrowser.open("https://www.youtube.com")

def run_app(cmd_list):
    try:
        subprocess.Popen(cmd_list)
        print(f'Запущено: {''.join(cmd_list)}')
        logging.info(f"Запуск: {' '.join(cmd_list)}")
    except FileNotFoundError:
        print(f'Не найдено: {cmd_list[0]}')
        logging.error(f"Не найдено приложение: {cmd_list[0]}")

def run_timer_process(minutes, label):
    try:
        proc = subprocess.Popen([sys.executable, 'focus_timer.py',
                                 '--minutes', str(minutes),
                                 '--label', label])
        logging.info(f"Запуск таймера: {minutes} мин, {label}")
        proc.wait()
    except FileNotFoundError:
        print('focus_timer.py не найден рядом с launcher.py')
        logging.error("focus_timer.py не найден")


def main():
    logging.basicConfig(filename='launcher.log',
                        filemode='a',
                        level=logging.INFO,
                        format='%(asctime)s %(levelname)s %(message)s',
                        encoding='utf-8')
    logging.info("Лаунчер запущен")
    while True:
        show_menu()
        choice = input("Выбор: ").strip()
        print(f"Ты выбрал: {choice}")
        try:
            if choice == '0':
                print('Выход из программы')
                break
            elif choice == '1':
                print('Режим: работаю')
                mode_work()
            elif choice == '2':
                print('Режим: учусь')
                mode_study()
            elif choice == '3':
                print('Режим: отдыхаю')
                mode_rest()
            else:
                print('Некорректный выбор. Введите цифру от 0 до 3')
        except KeyboardInterrupt:
            print('Выход')
            logging.info("Лаунчер остановлен пользователем")


if __name__ == "__main__":
    main()