#Завдання
#За допомогою Python створіть БД sqlite3 та таблицю в якій зберігаються облікові записи користувачів. Таблиця повинна мати як мінімум наступні стовпці:
#login - ім'я користувача
#password -  зашифрованний пароль у вигляді хешу
#full_name - повне ПІБ користувача.
#Розробіть програму на python, яка містить у собі наступні функції:
#Додавання нових користувачів
#Оновлення паролю користувачів
#Перевірки автентифікації, тобто введеного паролю користувача. пароль користувач вводить з консолі, зчитування за допомогою методу input()
#Завантажити виконане завдання та файл БД на персональний github

import sqlite3
import hashlib

# Назва файлу бази даних
DB_NAME = "users_db.sqlite"


def hash_password(password):
    """Допоміжна функція для хешування паролю за допомогою SHA-256"""
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def init_db():
    """Створення бази даних та таблиці, якщо вона не існує"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Створюємо таблицю. login є первинним ключем (PRIMARY KEY), щоб уникнути дублікатів.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            login TEXT PRIMARY KEY,
            password TEXT NOT NULL,
            full_name TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def add_user(login, password, full_name):
    """1. Додавання нового користувача"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    hashed_password = hash_password(password)

    try:
        cursor.execute('''
            INSERT INTO users (login, password, full_name)
            VALUES (?, ?, ?)
        ''', (login, hashed_password, full_name))
        conn.commit()
        print(f"Користувача '{login}' успішно додано.")
    except sqlite3.IntegrityError:
        print(f"Помилка: Користувач з логіном '{login}' вже існує у базі.")
    finally:
        conn.close()


def update_password(login, new_password):
    """2. Оновлення паролю користувача"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    hashed_password = hash_password(new_password)

    cursor.execute('''
        UPDATE users
        SET password = ?
        WHERE login = ?
    ''', (hashed_password, login))

    if cursor.rowcount > 0:
        print(f"Пароль для користувача '{login}' успішно оновлено.")
        conn.commit()
    else:
        print(f"Помилка: Користувача '{login}' не знайдено.")

    conn.close()


def authenticate(login):
    """3. Перевірка автентифікації користувача (пароль вводиться з консолі)"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Шукаємо користувача за логіном
    cursor.execute('SELECT password, full_name FROM users WHERE login = ?', (login,))
    result = cursor.fetchone()

    if result is None:
        print(f"Користувача з логіном '{login}' не знайдено.")
        conn.close()
        return False

    stored_password_hash, full_name = result
    conn.close()

    # Запитуємо пароль з консолі
    entered_password = input(f"Введіть пароль для користувача {login}: ")
    entered_password_hash = hash_password(entered_password)

    # Перевіряємо збіг хешів
    if entered_password_hash == stored_password_hash:
        print(f"Автентифікація успішна! Вітаємо, {full_name}.")
        return True
    else:
        print("Помилка автентифікації: Невірний пароль.")
        return False


#  Блок для перевірки роботи програми 
if __name__ == "__main__":
    # Ініціалізуємо БД
    init_db()

    print("--- 1. Додавання користувачів ---")
    add_user("admin", "super_secret123", "Адміністратор Системи")
    add_user("nikol-afk", "my_password_2026", "Рустамова Вікторія Романівна")

    print("\n--- 2. Оновлення паролю ---")
    update_password("admin", "new_secret_456")

    print("\n--- 3. Автентифікація ---")
    # Програма зупиниться і чекатиме вашого вводу в консолі PyCharm
    authenticate("nikol-afk")