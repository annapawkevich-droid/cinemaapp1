from domain.models import Booking
from payments.apple_pay import PaymentProcessor


class BookingService:
    def __init__(self, movie_repo, pricing, payments: PaymentProcessor):
        self.movie_repo = movie_repo
        self.pricing = pricing
        self.payments = payments

    def create_booking(self, user: str, movie_id: str, tickets: int) -> Booking:
        movie = self.movie_repo.get(movie_id)
        if not movie:
            raise ValueError("Немає такого фільму (неправильний ID).")

        if tickets <= 0:
            raise ValueError("Квитків має бути більше 0.")

        total = self.pricing.total(movie.price_uah, tickets)
        return Booking.create(user, movie, tickets, total)

    def pay(self, booking: Booking, method: str, card_number="", expiry="", cvv=""):
        if method == "1":
            ok, msg = self.payments.apple_pay(booking.total_uah)
        else:
            ok, msg = self.payments.card_pay(booking.total_uah, card_number, expiry, cvv)

        booking.status = "PAID" if ok else "CANCELLED"
        return booking, msg
