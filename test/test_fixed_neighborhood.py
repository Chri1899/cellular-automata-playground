from src.neighborhood.fixed_neighborhood import FixedNeighborhood
from src.cell_space import CellSpace


def main():
    world = CellSpace(5)
    neighborhood = FixedNeighborhood(1)

    print(neighborhood.get_neighbors(world, 2))


if __name__ == "__main__":
    main()
