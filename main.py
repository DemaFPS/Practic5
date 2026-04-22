from models.client import Client
from models.scooter import Scooter
from models.arenda import Arenda

def create_sample_scooters():
    """Создаёт массив тестовых самокатов."""
    scooters = [
        Scooter(scooter_id=101, battery_percent=100.0, price_per_minute=5.0, x=10.0, y=20.0),
        Scooter(scooter_id=102, battery_percent=60.0, price_per_minute=7.0, x=10.0, y=30.0),
        Scooter(scooter_id=103, battery_percent=30.0, price_per_minute=3.0, x=10.0, y=100.0),
        Scooter(scooter_id=104, battery_percent=90.0, price_per_minute=6.0, x=10.0, y=35.0)
    ]
    return scooters

def input_client_data():
    """Вводит данные клиента с консоли."""
    print("=== ВВОД ДАННЫХ КЛИЕНТА ===")
    first_name = input("Имя: ").strip()
    last_name = input("Фамилия: ").strip()
    patronymic = input("Отчество: ").strip()
    age = int(input("Возраст: "))
    passport_number = input("Номер паспорта (10 цифр): ").strip()
    balance = float(input("Баланс счёта (руб.): "))
    arenda_time_minutes = int(input("Желаемое время аренды (минуты): "))
    x = float(input("Координата X (метры): "))
    y = float(input("Координата Y (метры): "))

    return Client(
        first_name=first_name,
        last_name=last_name,
        patronymic=patronymic,
        age=age,
        passport_number=passport_number,
        balance=balance,
        arenda_time_minutes=arenda_time_minutes,
        x=x,
        y=y
    )

def main():
    scooters = create_sample_scooters()
    print("\nДоступные самокаты:")
    for i, scooter in enumerate(scooters, 1):
        print(f"\n{i}. {scooter}")
    client = input_client_data()
    if not client.is_valid():
        print("\nОшибка: Клиент не соответствует требованиям.")
        print("Причина: возраст младше 18 лет или неверный номер паспорта (должно быть 10 цифр).")
        return

    print("\nКлиент введён корректно. Поиск подходящего самоката...")

    arenda = Arenda()
    successful_scooter = None

    for scooter in scooters:
        if arenda.mozhet_arendovat(client, scooter):
            successful_scooter = scooter
            break

    if successful_scooter is None:
        print("\nНет подходящего самоката: расстояние >200 м, недостаточно заряда или средств.")
        return
    if arenda.oformit_arendu(client, successful_scooter):
        arenda.print_info()
        print("\n=== ИЗМЕНЁННЫЕ ДАННЫЕ КЛИЕНТА ===")
        print(client)
        print("\n=== ИЗМЕНЁННЫЕ ДАННЫЕ САМОКАТА ===")
        print(successful_scooter)
    else:
        print("\nНе удалось оформить аренду по неизвестной причине.")

if __name__ == "__main__":
    main()