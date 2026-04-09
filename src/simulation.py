from src.cell_space import CellSpace
from src.neighborhood.neighborhood import Neighborhood
from src.rule.rule import Rule
from src.stepper.stepper import Stepper


class Simulation:

    def __init__(self, cell_space: CellSpace, neighborhood: Neighborhood, rule: Rule, stepper: Stepper):
        self.history = list()
        self.history.append(cell_space)
        self.neighborhood = neighborhood
        self.rule = rule
        self.stepper = stepper

    def step(self, generations):
        for _ in range(generations):
            next_generation = self.stepper.step(self.history[-1], self.neighborhood, self.rule)
            self.history.append(next_generation)

    # TODO: Start,Stop, Pause, Reset methods

