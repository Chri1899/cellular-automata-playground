from abc import ABC, abstractmethod


class Renderer(ABC):

    @abstractmethod
    def render(self, history: list, filepath: str | None = None):
        pass
