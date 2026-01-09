from typing import List, Optional
from domain.models import Movie


class MovieRepository:
    def __init__(self, movies: List[Movie]):
        self.movies = movies

    def list_all(self) -> List[Movie]:
        return self.movies

    def get(self, movie_id: str) -> Optional[Movie]:
        for m in self.movies:
            if m.id == movie_id:
                return m
        return None
