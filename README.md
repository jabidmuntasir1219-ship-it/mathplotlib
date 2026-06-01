# Custom Desmos-like Graphing & Equation Solver Engine 🧮📊

A Python-based lightweight mathematical engine that parses, solves, and plots algebraic equations in a 2D Cartesian coordinate system. It uses **SymPy** for symbolic computation (algebraic solving) and **Matplotlib** for rendering graphs, mimicking core functionalities of graphing calculators like Desmos.

---

## 🚀 Features

*   **String Equation Parsing:** Input equations directly as raw strings (e.g., `y = x**2 - 5*x + 6`).
*   **Symbolic Solver:** Automatically extracts Left-Hand Side (LHS) and Right-Hand Side (RHS) to solve equations for $y$ using SymPy.
*   **Discrete Coordinate Plotting:** Evaluates the solved function over a range of continuous points to plot a crisp 2D graph.
*   **Safe Domain Evaluation:** Automatically filters out complex/imaginary roots and infinite values (`yv.is_real` and `yv.is_finite`) to prevent mathematical plotting errors.

---

## 📂 Repository Structure

The project is structured under the `api` directory:
```text
api/
├── main.py          # Main execution file containing parsing and core logic
└── temp.py          # Plotting and visualization engine module
