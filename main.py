#Завдання 1: Аналізатор лог-файлів
#Напишіть функцію analyze_log_file(log_file_path), яка приймає шлях до файлу журналу http-сервера (текстового файлу). Функція повинна:
#Прочитати кожний рядок файлу. Типовий лог-файл “apache_logs.txt” додається
#Визначити кількість входжень унікальний кодів відповідей http-сервера (наприклад, 200, 404, 500 і т.д.).
#Зберегти результати у словнику, де ключем є код відповіді, а значенням - кількість його входжень.
#Обробити можливі винятки, такі як відсутність файлу (FileNotFoundError) або помилки читання файлу (IOError), виводячи інформативне повідомлення про помилку.
#Повернути отриманий словник з результатами аналізу.

def analyze_log_file(log_file_path):
    status_counts = {}

    try:
        with open(log_file_path, 'r', encoding='utf-8') as file:
            for line in file:

                parts = line.split('"')

                if len(parts) >= 3:
                    # Беремо частину рядка після запиту (наприклад, " 200 1024")
                    status_info = parts[-1].strip().split()

                    if status_info:
                        status_code = status_info[0]

                        if status_code.isdigit() and len(status_code) == 3:
                            status_counts[status_code] = status_counts.get(status_code, 0) + 1

    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{log_file_path}' не знайдено. Перевірте правильність імені та шляху.")
    except IOError as e:
        print(f"Помилка вводу/виводу при спробі прочитати файл '{log_file_path}': {e}")

    return status_counts


#Завдання 2: Генератор хешів файлів
#Створіть функцію generate_file_hashes(*file_paths), яка приймає список шляхів до файлів. Для кожного файлу у списку функція повинна:
#Відкрити файл у бінарному режимі для читання.
#Обчислити хеш SHA-256 вмісту файлу.
#Зберегти результати у словнику, де ключем є шлях до файлу, а значенням - його SHA-256 хеш (у шістнадцятковому форматі).
#Обробити можливі винятки, такі як відсутність файлу (FileNotFoundError) або помилки читання файлу (IOError), виводячи відповідне повідомлення.
#3Повернути словник з хешами файлів.
#ля обчислення хешів скористайтеся бібліотекою hashlib.


import hashlib
def generate_file_hashes(*file_paths):
    file_hashes = {}

    for file_path in file_paths:
        try:
            # Відчиняю файл у бінарному режимі
            with open(file_path, 'rb') as file:

                content = file.read()
                # Обчисляю SHA-256 та отримуємо рядок у шістнадцятковому форматі
                hash_hex = hashlib.sha256(content).hexdigest()
                # Зберігаю результат у словник
                file_hashes[file_path] = hash_hex

        except FileNotFoundError:
            print(f"Помилка: Файл за шляхом '{file_path}' не знайдено.")
        except IOError as e:
            print(f"Помилка вводу/виводу при спробі прочитати файл '{file_path}': {e}")

    return file_hashes


