from src.analyzer import Analyzer
from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.cell_space import CellSpace
from src.rule.wolfram_rule import WolframRule
from src.simulation import Simulation
from src.stepper.synchronous_stepper import SynchronousStepper


def main():
    world = CellSpace(5)
    neighborhood = ToroidalNeighborhood(1)
    rule = WolframRule(110)
    stepper = SynchronousStepper()
    simulation = Simulation(world, neighborhood, rule, stepper)
    analyzer = Analyzer()
    generations = 5

    simulation.step(generations)

    for gen in simulation.history:
        print(gen.cells)
        print(analyzer.count_living_cells(gen))

if __name__ == "__main__":
    main()
