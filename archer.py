import random

from personnage import Personnage


class Archer(Personnage):
    """Tire des flèches (10 dégâts si le tir réussit). Sans flèche : coup de dague (2 dégâts)."""

    def __init__(self, nom: str, pv: int, dexterite: float, fleches: int) -> None:
        # À COMPLÉTER (s'inspirer du constructeur de Guerrier)
        super().__init__(nom, pv)
        self._dexterite: float = dexterite # dexterite : probabilité de toucher, dans ]0, 1]
        self._fleches: int = fleches

    def get_fleches(self) -> int:
        # À COMPLÉTER
        return self._fleches

    def attaquer(self) -> int:
        # À COMPLÉTER
        # - sans flèche : coup de dague, 2 dégâts
        if self._fleches <= 0:
            return 2
        else:
            self._fleches -= 1
            if random.random() < self._dexterite:
                return 10
            else:
                return 0

    def __str__(self) -> str:
        # Exemple : "Robin (40/40 PV) [15 flèches]"  ->  super().__str__() donne déjà le début !
        print(f"le personnage {self._nom} a {self._pv}/{self._pv_max} PV et {self._fleches} flèches")
        # À COMPLÉTER
        pass
