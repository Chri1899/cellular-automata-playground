from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.cell_space import CellSpace
from src.rule.wolfram_rule import WolframRule


def main():
    world = CellSpace(10)
    neighborhood = ToroidalNeighborhood(1)
    rule = WolframRule(110)

    print(rule.apply_rule(neighborhood.get_neighbors(world, 5)))


if __name__ == "__main__":
    main()
