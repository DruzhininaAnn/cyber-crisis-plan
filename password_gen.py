import secrets
import string


def generate_password(lenght=16):
    # Создание набора из букв, цифр и спецсимволов для генерации.
    alphabet = string.ascii_letters + string.digits + "!@#$&*"
    # Генерация безопасного (сложного пароля).
    password = "".join(secrets.choice(alphabet) for _ in range(lenght))
    return password


if __name__ == "__main__":
    print("Ваш новый надёжный пароль:", generate_password())
