from src.stepper.stepper import Stepper


class SynchronousStepper(Stepper):

    def __init__(self):
        pass

    def step(self, cell_space, neighborhood, rule):
        new_cell_space = cell_space.copy()

        for i in range(cell_space.get_size()):
            neighbors = neighborhood.get_neighbors(cell_space, i)
            new_state = rule.apply_rule(neighbors)
            new_cell_space.cells[i] = new_state

        return new_cell_space
