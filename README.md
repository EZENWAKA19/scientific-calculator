# Scientific Calculator

A modular scientific calculator built with Python, featuring arithmetic,
trigonometry, logarithms, input validation, automated testing, calculation
history, and mathematical visualization.

## Project Overview

This project demonstrates reusable scientific computing using Python's
standard library and Matplotlib. Its modular architecture improves
maintainability, readability, and testability.

## Features

### Arithmetic
- Addition, subtraction, multiplication, and division.
- Powers, square roots, and real cube roots.
- Factorials, absolute values, and percentages.

### Trigonometry
- Sine, cosine, and tangent.
- Degree and radian support.
- Angle conversion.
- Inverse trigonometric functions.

### Logarithms and Exponentials
- Natural, base-10, and base-2 logarithms.
- Custom-base logarithms.
- Exponential calculations.

### Additional Capabilities
- Input validation and mathematical error handling.
- CSV calculation history.
- Automated unit tests.
- Executable Jupyter experiment notebook.
- Sine and cosine visualization.

## Project Structure

```text
scientific-calculator/
├── notebooks/
│   └── scientific_calculator_experiment.ipynb
├── src/
│   ├── __init__.py
│   ├── calculator.py
│   ├── trigonometry.py
│   ├── logarithms.py
│   ├── validation.py
│   └── history.py
├── tests/
│   ├── __init__.py
│   ├── test_calculator.py
│   ├── test_trigonometry.py
│   └── test_logarithms.py
├── results/
│   ├── calculation_history.csv
│   └── trigonometric_functions.png
├── README.md
├── requirements.txt
└── .gitignore
```

## Technologies

- Python 3
- Matplotlib
- Jupyter Notebook
- unittest
- CSV file handling
- Git and GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/EZENWAKA19/scientific-calculator.git
cd scientific-calculator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

The core calculation modules use Python's standard library.
Matplotlib is required for visualization.

## Usage

Run examples from the repository root.

### Import the modules

```python
from src import calculator, trigonometry, logarithms, history
```

### Arithmetic

```python
print(calculator.add(10, 5))
print(calculator.multiply(4, 6))
print(calculator.square_root(144))
print(calculator.factorial(5))
```

### Trigonometry

```python
print(trigonometry.sine(30))
print(trigonometry.cosine(60))
print(trigonometry.tangent(45))
```

Angles default to degrees. Radians can also be used:

```python
import math
print(trigonometry.sine(math.pi / 6, unit='radians'))
```

### Logarithms

```python
import math
print(logarithms.natural_log(math.e))
print(logarithms.common_log(100))
print(logarithms.binary_log(8))
print(logarithms.logarithm(16, 2))
```

### Calculation history

```python
history.record_calculation('addition', [10, 5], 15)
records = history.read_history()
print(records)
```

## Running the Tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

The project currently includes 56 automated tests.

## Experiment Notebook

Open `notebooks/scientific_calculator_experiment.ipynb`.
It demonstrates calculations, validation, error handling,
history retrieval, and trigonometric visualization.

## Results

The project includes 12 sample calculation records and a
sine/cosine visualization over one complete cycle.

## Design and Validation

The project separates mathematical operations, validation,
and history management into reusable modules.
Invalid inputs are handled through explicit exceptions.
Small floating-point representation differences are normal.

## Limitations

- Complex-number results are not supported by the power operation.
- Square roots require non-negative real inputs.
- Factorials require non-negative integers.
- Logarithms require positive arguments and valid bases.
- No graphical user interface is currently included.

## Future Improvements

- Interactive command-line interface.
- Graphical user interface.
- Equation parsing.
- Numerical differentiation and integration.
- Statistical and engineering functions.

## Author

**EZENWAKA19**

## License

This project will be distributed under the MIT License.
See the LICENSE file for licensing terms.
