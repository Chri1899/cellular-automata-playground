from src.render.renderer import Renderer
from matplotlib import pyplot as plt


class MatplotlibRenderer(Renderer):

    def __init__(self):
        pass

    def render(self, history: list, filepath: str | None = None):
        grid = list() 

        for i in range(len(history)):
            grid.append(history[i].cells)
            
        plt.imshow(grid, cmap="binary")

        if isinstance(filepath, str):
            plt.savefig(filepath)
        else:
            plt.savefig("output/temp.png")
        

