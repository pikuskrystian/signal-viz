#include "fft.h"
#include <fftw3.h>
#include <algorithm>

void FFT::compute(const std::vector<double>& input, std::vector<std::complex<double>>& output) {
    size_t N = input.size();
    output.resize(N);
    
    fftw_complex* in = fftw_alloc_complex(N);
    fftw_complex* out = fftw_alloc_complex(N);
    fftw_plan plan = fftw_plan_dft_1d(N, in, out, FFTW_FORWARD, FFTW_ESTIMATE);
    
    for (size_t i = 0; i < N; ++i) {
        in[i][0] = input[i];
        in[i][1] = 0.0;
    }
    
    fftw_execute(plan);
    
    for (size_t i = 0; i < N; ++i) {
        output[i] = std::complex<double>(out[i][0], out[i][1]);
    }
    
    fftw_destroy_plan(plan);
    fftw_free(in);
    fftw_free(out);
}

void FFT::computeReal(const std::vector<double>& input, std::vector<double>& magnitudes) {
    std::vector<std::complex<double>> complexOutput;
    compute(input, complexOutput);
    
    size_t N = complexOutput.size();
    magnitudes.resize(N / 2);
    
    for (size_t i = 0; i < magnitudes.size(); ++i) {
        magnitudes[i] = std::abs(complexOutput[i]) * 2.0 / N;
    }
}

std::vector<double> FFT::hammingWindow(size_t N) {
    std::vector<double> window(N);
    for (size_t i = 0; i < N; ++i) {
        window[i] = 0.54 - 0.46 * std::cos(2.0 * M_PI * i / (N - 1));
    }
    return window;
}

std::vector<double> FFT::hannWindow(size_t N) {
    std::vector<double> window(N);
    for (size_t i = 0; i < N; ++i) {
        window[i] = 0.5 * (1.0 - std::cos(2.0 * M_PI * i / (N - 1)));
    }
    return window;
}
