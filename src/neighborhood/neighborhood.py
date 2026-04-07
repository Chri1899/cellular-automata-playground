from abc import ABC, abstractmethod

from src.cell_space import CellSpace

class Neighborhood(ABC):

    @abstractmethod
    def get_neighbors(self, cellspace: CellSpace, cell_index) -> list:
        pass

