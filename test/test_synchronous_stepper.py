from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.cell_space import CellSpace
from src.rule.wolfram_rule import WolframRule
from src.stepper.synchronous_stepper import SynchronousStepper


def main():
    world = CellSpace(5)
    neighborhood = ToroidalNeighborhood(1)
    rule = WolframRule(110)
    stepper = SynchronousStepper()

    print(stepper.step(world, neighborhood, rule).cells)

if __name__ == "__main__":
    main()
