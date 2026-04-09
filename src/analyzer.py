from src.cell_space import CellSpace


class Analyzer:

    def __init__(self):
        pass

    def count_living_cells(self, cell_space: CellSpace):
        living_count = 0
        for i in range(cell_space.get_size()):
            if cell_space.get_cell(i) == 1:
                living_count += 1

        return living_count
