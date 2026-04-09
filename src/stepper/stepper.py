from abc import ABC, abstractmethod

from src.cell_space import CellSpace
from src.rule.rule import Rule
from src.neighborhood.neighborhood import Neighborhood


class Stepper(ABC):

    @abstractmethod
    def step(self, cell_space : CellSpace, neighborhood: Neighborhood, rule: Rule) -> CellSpace:
        pass
