import argparse
import time
from datetime import datetime


def parse_args():
    parser = argparse.ArgumentParser(description="Параметры таймера", 
                                     epilog='Пример: python focus_timer.py --minutes 5')
    parser.add_argument('--minutes', type=int, default=25, help='Время в минутах')
    parser.add_argument('--label', type=str, default='Время работы', help='Название сеанса')
    return parser.parse_args() # возвращает объект Namespace с полями args.minutes, args.label

def log_session(label, minutes, status):
    with open('focus_log.txt', 'a', encoding='utf-8') as f:
        f.write(f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}| {label} | {minutes} мин | {status}\n')

def run_timer(minutes, label):
    print("Старт:", datetime.now().strftime("%H:%M:%S"))
    remaining = minutes * 60
    try:
        while remaining > 0: 
            ss = remaining % 60
            mm = remaining // 60
            print(f'\rОсталось {mm:02d}:{ss:02d}', end='', flush=True)
            time.sleep(1)
            remaining -= 1
        print('\nВремя вышло!')
        log_session(label, minutes, status='завершён') 
    except KeyboardInterrupt:
        print('\nТаймер прерван пользователем')
        log_session(label, minutes, status='таймер прерван') 

def main():
    args = parse_args()
    run_timer(args.minutes, args.label)

if __name__ == "__main__":
    main()