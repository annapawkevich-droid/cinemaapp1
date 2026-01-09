from domain.models import Movie
from repositories.movie_repo import MovieRepository
from pricing.pricing import StandardPricing, StudentPricing
from payments.apple_pay import PaymentProcessor
from services.booking_service import BookingService


class Container:
    def __init__(self):
        self.movie_repo = MovieRepository([
            Movie("1", "A Minecraft Movie", 190),
            Movie("2", "Lilo & Stitch (2025)", 210),
            Movie("3", "Superman (2025)", 250),
            Movie("4", "Jurassic World: Rebirth", 280),
            Movie("5", "Zootopia 2", 200),
            Movie("6", "Avatar: Fire and Ash", 300),
            Movie("7", "Ne Zha 2", 170),
        ])

        self.standard = StandardPricing()
        self.student = StudentPricing()
        self.payments = PaymentProcessor()

    def get_service(self, is_student: bool) -> BookingService:
        pricing = self.student if is_student else self.standard
        return BookingService(self.movie_repo, pricing, self.payments)
