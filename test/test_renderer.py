from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.cell_space import CellSpace
from src.render.matplotlib_renderer import MatplotlibRenderer
from src.rule.wolfram_rule import WolframRule
from src.simulation import Simulation
from src.stepper.synchronous_stepper import SynchronousStepper


def main():
    world = CellSpace(51)
    neighborhood = ToroidalNeighborhood(1)
    rule = WolframRule(30)
    stepper = SynchronousStepper()
    simulation = Simulation(world, neighborhood, rule, stepper)
    matplot_renderer = MatplotlibRenderer()
    generations = 100 

    simulation.step(generations)
    
    test_matplotlib_renderer(simulation, matplot_renderer)

def test_matplotlib_renderer(simulation: Simulation, renderer: MatplotlibRenderer):
    renderer.render(simulation.history, "output/test.png")

if __name__ == "__main__":
    main()
