from src.neighborhood.neighborhood import Neighborhood


class FixedNeighborhood(Neighborhood):

    def __init__(self, radius):
        self.radius = radius


    def get_neighbors(self, cellspace, cell_index):
        neighors = list()
        for i in range(-self.radius, self.radius + 1):
            pos = cell_index + i

            if pos >= 0 and pos < cellspace.get_size():
                neighors.append(cellspace.get_cell(pos))
            else:
                neighors.append(0)

        return neighors
                
