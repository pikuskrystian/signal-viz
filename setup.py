from setuptools import setup, find_packages
from pybind11/setup_helpers import Pybind11Extension, build_ext

ext_modules = [
    Pybind11Extension(
        "math_engine",
        ["cpp/math_engine.cpp", "cpp/fft.cpp", "cpp/signal_gen.cpp", "cpp/buffer.cpp"],
        include_dirs=[],
        libraries=["fftw3"],
        language="c++",
    ),
]

setup(
    name="signal_viz",
    version="0.1.0",
    packages=find_packages(),
    ext_modules=ext_modules,
    cmdclass={"build_ext": build_ext},
    install_requires=["pybind11>=2.10.0", "numpy>=1.21.0"],
)
