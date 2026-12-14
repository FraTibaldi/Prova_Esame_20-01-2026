from dataclasses import dataclass

from model.artist import Artist


@dataclass
class Connection:
    artist1: Artist
    artist2: Artist
    weight: int

    def __str__(self) -> str:
        return f"{self.artist1} {self.artist2} {self.weight}"