from src.neighborhood.neighborhood import Neighborhood


class ToroidalNeighborhood(Neighborhood):

    def __init__(self, radius):
        self.radius = radius

    def get_neighbors(self, cellspace , cell_index):
        neighbors = list()

        for i in range(-self.radius, self.radius + 1):
            neighbors.append(cellspace.get_cell((cell_index + i) % cellspace.get_size()))
            
        return neighbors
