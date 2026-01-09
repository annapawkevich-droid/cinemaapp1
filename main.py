from app.container import Container


def main():
    c = Container()
    user = input("Ім'я: ").strip() or "Guest"

    while True:
        print("\n=== CINEMA APP ===")
        print("1) Показати фільми")
        print("2) Купити квитки")
        print("0) Вихід")

        choice = input("Обери: ").strip()

        if choice == "0":
            print("Бувай 👋")
            break

        if choice == "1":
            print("\nФільми:")
            for m in c.movie_repo.list_all():
                print(f"{m.id}. {m.title} — {m.price_uah} грн")
            continue

        if choice == "2":
            print("\nФільми:")
            for m in c.movie_repo.list_all():
                print(f"{m.id}. {m.title} — {m.price_uah} грн")

            movie_id = input("\nID фільму: ").strip()
            tickets = int(input("Скільки квитків? ").strip())

            is_student = input("Студент? (y/n): ").strip().lower() == "y"
            service = c.get_service(is_student)

            booking = service.create_booking(user, movie_id, tickets)

            print(f"\nБронювання {booking.id}")
            print(f"Фільм: {booking.movie.title}")
            print(f"Квитків: {booking.tickets}")
            print(f"Сума: {booking.total_uah} грн")

            print("\nОплата:")
            print("1) Apple Pay (рандом)")
            print("2) Карта (16 цифр + MM/YY + CVV)")

            method = input("Обери 1 або 2: ").strip()

            card_number = expiry = cvv = ""
            if method == "2":
                card_number = input("Номер карти (16 цифр): ").strip()
                expiry = input("Строк (MM/YY): ").strip()
                cvv = input("CVV (3 цифри): ").strip()

            booking, msg = service.pay(booking, method, card_number, expiry, cvv)

            print("\n" + msg)
            print("Статус:", booking.status)
            continue

        print("Невірна команда.")


if __name__ == "__main__":
    main()
