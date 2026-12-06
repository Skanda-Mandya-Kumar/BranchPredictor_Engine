# BranchPredictor_Engine

Independent educational implementations in Python and C++17.

## Motivation

I wanted to start with the simplest useful answer to a frontend question: can a CPU learn whether a branch is usually taken?

## Problem Statement

A single unexpected outcome can destabilize a one-bit predictor; finite tables also alias.

## Project Objectives

Explore PC-indexed two-bit counters and hysteresis.

## Architecture

```text
PC → two-bit counter → prediction → outcome update.
```

## Repository layout

| Path | Language / purpose |
|---|---|
| model.py | Python reference API |
| demo.py | Python runnable example |
| test_model.py | Python reference tests |
| cpp/main.cpp | Standalone C++17 model and demonstration |
| cpp/CMakeLists.txt | C++ build configuration |
| docs/architecture.md | Broader planned design |
| .github/workflows/tests.yml | Python CI |

## Python

Requires Python 3.10+, standard library only.

```bash
python demo.py
python -m unittest discover -v
```

## C++

Requires a C++17 compiler and optionally CMake 3.16+.

```bash
cmake -S cpp -B build
cmake --build build
./build/simulator
```

Alternatively: `g++ -std=c++17 -O2 cpp/main.cpp -o simulator && ./simulator`.

Run commands from the repository root after cloning. Edit demo.py or cpp/main.cpp to change the example workload. The implementations are independent; no Python/C++ bindings are required.

## Limitations

Bimodal only; no TAGE or Gshare. Neither benchmarking nor hardware validation is claimed. C++ build execution has not been verified. Broader design features are planned, not implemented.
