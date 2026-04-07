from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.cell_space import CellSpace


def main():
    world = CellSpace(5)
    neighborhood = ToroidalNeighborhood(1)

    print(neighborhood.get_neighbors(world, 0))


if __name__ == "__main__":
    main()
