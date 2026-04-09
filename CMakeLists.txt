cmake_minimum_required(VERSION 3.15)
project(signal_viz CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(pybind11 REQUIRED)

pybind11_add_module(math_engine
    cpp/math_engine.cpp
    cpp/fft.cpp
    cpp/signal_gen.cpp
    cpp/buffer.cpp
)

target_include_directories(math_engine PRIVATE cpp)

find_package(Threads REQUIRED)
target_link_libraries(math_engine PRIVATE Threads::Threads)

if(WIN32)
    target_link_libraries(math_engine PRIVATE libfftw3-3)
endif()
