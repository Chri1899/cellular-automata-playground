from src.cell_space import CellSpace
from math import log2


class Analyzer:

    def __init__(self):
        pass

    def count_living_cells(self, cell_space: CellSpace):
        living_count = 0
        for i in range(cell_space.get_size()):
            if cell_space.get_cell(i) == 1:
                living_count += 1

        return living_count

    def compare_generations(self, prev_cell_space: CellSpace, new_cell_space: CellSpace):
        result = dict()
        result.setdefault("difference_count", 0)
        result.setdefault("different_cells", list())

        if prev_cell_space.get_size() != new_cell_space.get_size():
            return result

        for i in range(prev_cell_space.get_size()):
            prev_cell = prev_cell_space.get_cell(i)
            new_cell = new_cell_space.get_cell(i)

            if (prev_cell == 1 and new_cell == 1) or (prev_cell == 0 and new_cell == 0):
                continue

            result["difference_count"] += 1
            result["different_cells"].append(i)

        return result

    def is_stable(self, history: list, length):
        if length > len(history):
            raise ValueError("Not enough history to check stability")

        for i in range(len(history) - length, len(history) - 1):
            prev_gen = history[i]
            next_gen = history[i + 1]

            comparison = self.compare_generations(prev_gen, next_gen)
            
            if comparison["difference_count"] != 0:
                return False

        return True

    def is_periodic(self, history: list, start, period):
        if start < 0 or start > len(history):
            raise ValueError("Not enough history to check stability")

        for i in range(start, len(history) - period):
            comparison = self.compare_generations(history[i], history[i + period])

            if comparison.get("difference_count") != 0:
                return False

        return True

    def change_rate(self, prev_generation: CellSpace, next_generation: CellSpace):
        comparison = self.compare_generations(prev_generation, next_generation)

        return comparison["difference_count"] / prev_generation.get_size() * 100

    def average_change_rate(self, history: list):
        sum_rate = 0

        for i in range(len(history) - 1):
            sum_rate += self.change_rate(history[i], history[i + 1])

        return round(sum_rate / (len(history) - 1), 2)

    def local_entropy(self, generation: CellSpace):
        living_cells = self.count_living_cells(generation) / generation.get_size()
        dead_cells = 1 - living_cells 

        if living_cells == 0 or dead_cells == 0:
            return 0

        return -living_cells * log2(living_cells) - dead_cells * log2(dead_cells)


