import numpy as np
from typing import Tuple, List


class ResistorGrid:
    """Rectangular grid of resistors; calculates currents, voltages and resistance with Kirchhoff's laws."""

    def __init__(self, width: int, height: int) -> None:
        if width < 2 or height < 2:
            raise ValueError("Both width and height must be at least 2.")
        self.width = width
        self.height = height
        self.resistance = 1.0
        self.source_voltage: float = 5.0
        self.shorted_resistors: List[int] = []
        self.burned_resistors: List[int] = []
        self.resistor_states = ["healthy"] * self.get_n_resistors()

    def get_width(self) -> int:
        return self.width

    def get_height(self) -> int:
        return self.height

    def set_resistance(self, resistance: float) -> None:
        if resistance <= 0:
            raise ValueError("Resistance must be a positive value.")
        self.resistance = resistance

    def get_resistance(self) -> float:
        return self.resistance

    def get_n_resistors(self) -> int:
        return (self.width - 1) * self.height + (self.height - 1) * self.width

    def get_n_nodes(self) -> int:
        return self.width * self.height

    def set_source_voltage(self, voltage: float) -> None:
        if voltage < 0:
            raise ValueError("Source voltage must be non-negative.")
        self.source_voltage = voltage

    def get_source_voltage(self) -> float:
        return self.source_voltage

    def get_links(self) -> List[Tuple[int, int]]:
        links = []
        for row in range(self.height):
            for col in range(self.width - 1):
                links.append((row * self.width + col, row * self.width + col + 1))
        for row in range(self.height - 1):
            for col in range(self.width):
                links.append((row * self.width + col, (row + 1) * self.width + col))
        return links

    def get_voltages(self) -> np.ndarray:
        num_nodes = self.get_n_nodes()
        A = np.zeros((num_nodes, num_nodes))
        b = np.zeros(num_nodes)
        for node1, node2 in self.get_links():
            A[node1, node1] += 1 / self.resistance
            A[node2, node2] += 1 / self.resistance
            A[node1, node2] -= 1 / self.resistance
            A[node2, node1] -= 1 / self.resistance
        A[0, :] = 0
        A[0, 0] = 1
        b[0] = self.source_voltage
        A[-1, :] = 0
        A[-1, -1] = 1
        b[-1] = 0
        return np.linalg.solve(A, b)

    def get_currents(self) -> np.ndarray:
        voltages = self.get_voltages()
        currents = []
        for resistor_index, (node1, node2) in enumerate(self.get_links()):
            if resistor_index in self.shorted_resistors:
                currents.append(1e12)
            elif resistor_index in self.burned_resistors:
                currents.append(0.0)
            else:
                currents.append((voltages[node1] - voltages[node2]) / self.resistance)
        return np.array(currents)

    def get_source_current(self) -> float:
        currents = self.get_currents()
        return np.sum(currents[:self.width - 1])

    def get_total_resistance(self) -> float:
        return self.source_voltage / self.get_source_current()

    def set_shorted(self, resistor_index: int) -> None:
        if not (0 <= resistor_index < self.get_n_resistors()):
            raise ValueError("Invalid resistor index.")
        if resistor_index not in self.shorted_resistors:
            self.shorted_resistors.append(resistor_index)

    def set_burned(self, resistor_index: int) -> None:
        if not (0 <= resistor_index < self.get_n_resistors()):
            raise ValueError("Invalid resistor index.")
        if resistor_index not in self.burned_resistors:
            self.burned_resistors.append(resistor_index)

    def set_healthy(self, resistor_index: int) -> None:
        if resistor_index in self.shorted_resistors:
            self.shorted_resistors.remove(resistor_index)
        if resistor_index in self.burned_resistors:
            self.burned_resistors.remove(resistor_index)


if __name__ == "__main__":
    grid = ResistorGrid(3, 2)
