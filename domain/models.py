from dataclasses import dataclass
from uuid import uuid4


@dataclass(frozen=True)
class Movie:
    id: str
    title: str
    price_uah: int 


@dataclass
class Booking:
    id: str
    user: str
    movie: Movie
    tickets: int
    total_uah: int
    status: str  # CREATED / PAID / CANCELLED

    @staticmethod
    def create(user: str, movie: Movie, tickets: int, total_uah: int) -> "Booking":
        return Booking(
            id=str(uuid4())[:8],
            user=user,
            movie=movie,
            tickets=tickets,
            total_uah=total_uah,
            status="CREATED",
        )
