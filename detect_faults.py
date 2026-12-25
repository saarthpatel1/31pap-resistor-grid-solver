from resistor_grid import ResistorGrid
import random


def detect_faults(grid: ResistorGrid, measured_total_resistance: float) -> str:
    """
    Detect faults in the resistor grid by comparing the measured total resistance
    with the expected resistance for healthy, burned, or shorted resistors.
    Returns "healthy", "burned", or "shorted".
    """
    grid.set_healthy(0)
    healthy_resistance = grid.get_total_resistance()
    if abs(measured_total_resistance - healthy_resistance) < 1e-6:
        return "healthy"
    elif measured_total_resistance > healthy_resistance:
        return "burned"
    else:
        return "shorted"


if __name__ == "__main__":
    grid = ResistorGrid(4, 3)
    grid.set_source_voltage(10.0)
    print(f"Healthy grid resistance: {grid.get_total_resistance():.4f} ohms")
    faulty_resistor = random.randint(0, grid.get_n_resistors() - 1)
    fault_type = random.choice(["burned", "shorted"])
    if fault_type == "burned":
        grid.set_burned(faulty_resistor)
    else:
        grid.set_shorted(faulty_resistor)
    measured_resistance = grid.get_total_resistance()
    print(f"Measured resistance with fault: {measured_resistance:.4f} ohms")
    detected_fault = detect_faults(grid, measured_resistance)
    print(f"Detected fault: {detected_fault}")
