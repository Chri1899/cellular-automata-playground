from abc import ABC, abstractmethod


class Rule(ABC):

    @abstractmethod
    def apply_rule(self, neighbors):
        pass
