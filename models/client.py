class Client:
    """
    Класс, представляющий клиента, арендующего самокат.

    Атрибуты:
        first_name (str): Имя
        last_name (str): Фамилия
        patronymic (str): Отчество
        age (int): Возраст
        passport_number (str): Номер паспорта (10 цифр)
        balance (float): Количество денежных средств на счёте
        arenda_time_minutes (int): Желаемое время аренды (минуты)
        x (float): Координата X
        y (float): Координата Y
    """

    def __init__(self, first_name, last_name, patronymic, age, passport_number,
                 balance, arenda_time_minutes, x, y):
        self.first_name = first_name
        self.last_name = last_name
        self.patronymic = patronymic
        self.age = age
        self.passport_number = passport_number
        self.balance = balance
        self.arenda_time_minutes = arenda_time_minutes
        self.x = x
        self.y = y

    def is_valid(self):
        """
        Проверяет возраст: если возраст >= 18 и паспорт — 10 цифр
        """
        if self.age < 18:
            return False
        if not self.passport_number or not self.passport_number.isdigit():
            return False
        if len(self.passport_number) != 10:
            return False
        return True

    def get_full_name(self):
        """Возвращает полное ФИО клиента."""
        return f"{self.last_name} {self.first_name} {self.patronymic}"

    def __str__(self):
        return (f"Клиент: {self.get_full_name()}\n"
                f"Возраст: {self.age}\n"
                f"Паспорт: {self.passport_number}\n"
                f"Баланс: {self.balance:.2f} руб.\n"
                f"Желаемое время аренды: {self.arenda_time_minutes} мин.\n"
                f"Координаты: ({self.x}, {self.y})")