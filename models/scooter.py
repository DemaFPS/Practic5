class Scooter:
    """
    Класс, представляющий самокат.

    Атрибуты:
        scooter_id (int): Номер самоката
        battery_percent (float): Заряд батареи (%)
        price_per_minute (float): Стоимость минуты аренды
        x (float): Координата X
        y (float): Координата Y
    """

    def __init__(self, scooter_id, battery_percent, price_per_minute, x, y):
        self.scooter_id = scooter_id
        self.battery_percent = battery_percent
        self.price_per_minute = price_per_minute
        self.x = x
        self.y = y

    def max_minutes(self):
        """
        Возвращает максимальное количество минут работы с учётом заряда.
        1 минута снижает заряд на 2%.
        """
        return int(self.battery_percent // 2)

    def __str__(self):
        return (f"Самокат #{self.scooter_id}\n"
                f"Заряд: {self.battery_percent:.1f}%\n"
                f"Цена минуты: {self.price_per_minute:.2f} руб.\n"
                f"Координаты: ({self.x}, {self.y})")