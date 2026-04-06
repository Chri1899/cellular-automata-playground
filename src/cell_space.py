class CellSpace:
    """A simple one-dimensional list of cells"""

    def __init__(self, size):
        self.cells = self.generate_cells(size)

    def generate_cells(self, size):
        """Generates a one dimensional list of cells with the middle cell being active"""
        start_cells = list()
        for i in range(size):
            if i == size // 2:
                start_cells.insert(i, 1)
            else:
                start_cells.insert(i, 0)

        return start_cells

    def get_cell(self, index):
        """Returns value of the cell at given index"""
        return self.cells[index]

    def get_size(self):
        """Returns the size of the cell array"""
        return len(self.cells)

    def copy(self):
        """Returns a complete copy of the current cellspace"""
        new_copy = CellSpace(len(self.cells)) 
        new_copy.cells = self.cells.copy()

        return new_copy
        
