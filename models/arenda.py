import math

class Arenda:
    """
    Класс, представляющий аренду самоката.

    Атрибуты:
        scooter_id (int): Номер самоката
        full_name (str): ФИО клиента
        arenda_time (int): Время аренды (минуты)
        arenda_cost (float): Стоимость аренды
    """

    def __init__(self):
        self.scooter_id = None
        self.full_name = None
        self.arenda_time = None
        self.arenda_cost = None

    def mozhet_arendovat(self, client, scooter):
        """
        Проверяет, возможна ли аренда.
        """
        distance = math.hypot(client.x - scooter.x, client.y - scooter.y)
        if distance >= 200.0:
            return False

        if scooter.max_minutes() < client.arenda_time_minutes:
            return False

        cost = client.arenda_time_minutes * scooter.price_per_minute
        if client.balance < cost:
            return False

        return True

    def oformit_arendu(self, client, scooter):
        """
        Оформляет аренду: списывает деньги, уменьшает заряд, заполняет поля.
        """
        if not self.mozhet_arendovat(client, scooter):
            return False

        cost = client.arenda_time_minutes * scooter.price_per_minute

        client.balance -= cost
        scooter.battery_percent -= client.arenda_time_minutes * 2.0

        self.scooter_id = scooter.scooter_id
        self.full_name = client.get_full_name()
        self.arenda_time = client.arenda_time_minutes
        self.arenda_cost = cost

        return True

    def print_info(self):
        """Выводит информацию об аренде."""
        if self.scooter_id is None:
            print("\nАренда не оформлена.")
            return
        print("\n=== ИНФОРМАЦИЯ ОБ АРЕНДЕ (Абонемент) ===")
        print(f"Самокат №{self.scooter_id}")
        print(f"Арендатор: {self.full_name}")
        print(f"Время аренды: {self.arenda_time} мин.")
        print(f"Стоимость аренды: {self.arenda_cost:.2f} руб.")