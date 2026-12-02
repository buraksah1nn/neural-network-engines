# Neural Network Engines
# Basic Neural Network Engines in C++

A practice repository where I implement fundamental artificial neural network learning rules from scratch in C++ step by step and test them in the console. Once all engines are completed, they will be connected to a simple GUI.

## Progress

- [x] **Single-Layer Perceptron** (2D points, variable sample count, AND/XOR tests)
- [x] **Delta Learning Rule** (Continuous activation function and derivative-based update)
- [ ] **Single-Layer Multi-Class Network** (Separating regions for multiple classes)
- [ ] **Multi-Layer Perceptron (MLP)** (Backpropagation for non-linearly separable problems like XOR)
- [ ] **GUI Integration** (Visualizing points and decision boundaries)

## Folder Structure

- `engines/` — Separate C++ implementations of each learning rule.
- `gui/` — Interface files (to be added later).

## How to Run

You can compile and run any engine directly with a C++ compiler:

```bash
g++ engines/perceptron.cpp -o perceptron
./perceptron
