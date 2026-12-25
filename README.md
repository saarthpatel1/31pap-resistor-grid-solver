# Resistor-grid solver

Coursework from **31PAP Programming for Applied Physics (2024-2)** at TU/e, Assignment 3 (submitted December 2024). Pair work by Saarth Patel and Ufuk Halatoglu, originally submitted on TU/e GitLab and copied here in December 2026 with only light formatting changes.

## What the code does

- `resistor_grid.py` defines a `ResistorGrid` class for a rectangular grid of resistors. It builds the node links, sets up the conductance matrix from Kirchhoff's current law, solves for the node voltages with NumPy, and derives the resistor currents, source current and total resistance. Resistors can be marked as shorted, burned or healthy.
- `detect_faults.py` compares a measured total resistance with the healthy value to classify the grid as healthy, burned or shorted, and includes a small random-fault demonstration.

## Running it

Python with NumPy is required. Run the fault-detection demonstration with:

    python detect_faults.py

The course-provided assignment brief, tests and drawing/template code are not republished here.
