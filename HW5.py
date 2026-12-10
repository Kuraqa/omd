import sys
import datetime


original_write = sys.stdout.write


def my_write(string_text):
    if not string_text:
        return original_write(string_text)

    if string_text == '\n':
        return original_write(string_text)

    timestamp = datetime.datetime.now().strftime('[%Y-%m-%d %H:%M:%S]')
    has_newline = string_text.endswith('\n')
    body = string_text[:-1] if has_newline else string_text
    formatted = f'{timestamp}: {body}' + ('\n' if has_newline else '')

    return original_write(formatted)


def timed_output(function):
    def wrapper(*args, **kwargs):
        original_write = sys.stdout.write

        def timestamped_write(string_text):
            if not string_text or string_text == '\n':
                return original_write(string_text)

            timestamp = datetime.datetime.now().strftime('[%Y-%m-%d %H:%M:%S]')
            has_newline = string_text.endswith('\n')
            body = string_text[:-1] if has_newline else string_text
            formatted = f'{timestamp}: {body}' + ('\n' if has_newline else '')
            return original_write(formatted)

        sys.stdout.write = timestamped_write
        try:
            return function(*args, **kwargs)
        finally:
            sys.stdout.write = original_write

    return wrapper


@timed_output
def print_greeting(name):
    print(f'Hello, {name}!')

def redirect_output(filepath: str):
    def decorator(function):
        def wrapper(*args, **kwargs):
            original_stdout = sys.stdout
            with open(filepath, 'w', encoding='utf-8') as target_file:
                sys.stdout = target_file
                try:
                    return function(*args, **kwargs)
                finally:
                    sys.stdout = original_stdout

        return wrapper

    return decorator


@redirect_output('./function_output.txt')
def calculate():
    for power in range(1, 5):
        for num in range(1, 20):
            print(num**power, end=' ')
        print()


if __name__ == '__main__':
    
    # 1) Проверка на функцию my_write
    sys.stdout.write = my_write
    print('1, 2, 3')
    sys.stdout.write = original_write
    print('1, 2 3')

    # 2) Проверка на функцию timed_output
    print_greeting('Nikita')

    # 3) Проверка на функцию calculate
    calculate()
