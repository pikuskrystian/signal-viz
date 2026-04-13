# SignalViz

Desktop GUI application for signal visualization with C++ math engine and Python UI.

## Architecture

```
Python Layer (UI)          C++ Layer (Math)
├─ PyQt6 + PyQtGraph  ────► │  FFT, Signal Gen, Buffer
└─ pybind11 bindings       └─  Fast computations
```

## Requirements

- Python 3.8+
- CMake 3.15+
- C++17 compiler (MSVC, GCC, Clang)
- FFTW3 library
- pybind11

## Build

### Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Install FFTW3:

**Windows (vcpkg):**
```bash
vcpkg install fftw3:x64-windows
```

**Linux:**
```bash
sudo apt install libfftw3-dev
```

### Build C++ module:
```bash
mkdir build && cd build
cmake .. -DCMAKE_BUILD_TYPE=Release
cmake --build . --config Release
```

Or using setup.py:
```bash
python setup.py build_ext --inplace
```

## Run

```bash
cd python
python main.py
```

## Features

- **FFT Spectrum**: Generate waveforms and view frequency analysis
- **Real-time Plotting**: Live signal visualization
- **Custom Functions**: Plot user-defined mathematical expressions
