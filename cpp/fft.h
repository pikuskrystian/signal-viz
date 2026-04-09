#pragma once
#include <vector>
#include <complex>
#include <cmath>

class FFT {
public:
    static void compute(const std::vector<double>& input, std::vector<std::complex<double>>& output);
    static void computeReal(const std::vector<double>& input, std::vector<double>& magnitudes);
    static std::vector<double> hammingWindow(size_t N);
    static std::vector<double> hannWindow(size_t N);
};
