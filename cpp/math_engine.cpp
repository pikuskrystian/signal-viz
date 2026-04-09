#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <pybind11/numpy.h>
#include "fft.h"
#include "signal_gen.h"
#include "buffer.h"

namespace py = pybind11;

class MathEngine {
public:
    MathEngine(size_t bufferSize = 4096) : buffer_(bufferSize) {}
    
    void generateSignal(const std::string& type, double frequency, double amplitude,
                        double phase, double duration, double sampleRate) {
        SignalGenerator::WaveType wt;
        if (type == "sine") wt = SignalGenerator::WaveType::SINE;
        else if (type == "cosine") wt = SignalGenerator::WaveType::COSINE;
        else if (type == "square") wt = SignalGenerator::WaveType::SQUARE;
        else if (type == "sawtooth") wt = SignalGenerator::WaveType::SAWTOOTH;
        else if (type == "noise") wt = SignalGenerator::WaveType::NOISE;
        else throw std::runtime_error("Unknown wave type");
        
        lastSignal_ = SignalGenerator::generate(wt, frequency, amplitude, phase, duration, sampleRate);
        sampleRate_ = sampleRate;
    }
    
    void generateCustom(const std::string& expression, double duration, double sampleRate) {
        lastSignal_ = SignalGenerator::customFunction(expression, duration, sampleRate);
        sampleRate_ = sampleRate;
    }
    
    py::array_t<double> getLastSignal() const {
        return py::array_t<double>(lastSignal_.size(), lastSignal_.data());
    }
    
    py::array_t<double> computeFFT(bool useWindow = true) const {
        std::vector<double> signal = lastSignal_;
        if (useWindow && !signal.empty()) {
            auto window = FFT::hannWindow(signal.size());
            for (size_t i = 0; i < signal.size(); ++i) {
                signal[i] *= window[i];
            }
        }
        
        std::vector<double> magnitudes;
        FFT::computeReal(signal, magnitudes);
        return py::array_t<double>(magnitudes.size(), magnitudes.data());
    }
    
    double getSampleRate() const { return sampleRate_; }
    
    void pushToBuffer(const std::vector<double>& data) { buffer_.push(data); }
    void pushToBuffer(double value) { buffer_.push(value); }
    
    py::array_t<double> getBufferData(size_t count = 0) const {
        auto data = count > 0 ? buffer_.getLatest(count) : buffer_.getAll();
        return py::array_t<double>(data.size(), data.data());
    }
    
    void clearBuffer() { buffer_.clear(); }
    size_t getBufferSize() const { return buffer_.size(); }
    
private:
    std::vector<double> lastSignal_;
    double sampleRate_ = 44100.0;
    RingBuffer buffer_;
};

PYBIND11_MODULE(math_engine, m) {
    py::class_<MathEngine>(m, "MathEngine")
        .def(py::init<size_t>(), py::arg("bufferSize") = 4096)
        .def("generate_signal", &MathEngine::generateSignal,
             "Generate a signal waveform",
             py::arg("type"), py::arg("frequency"), py::arg("amplitude"),
             py::arg("phase"), py::arg("duration"), py::arg("sampleRate"))
        .def("generate_custom", &MathEngine::generateCustom,
             "Generate signal from custom expression",
             py::arg("expression"), py::arg("duration"), py::arg("sampleRate"))
        .def("get_signal", &MathEngine::getLastSignal)
        .def("compute_fft", &MathEngine::computeFFT, py::arg("useWindow") = true)
        .def("get_sample_rate", &MathEngine::getSampleRate)
        .def("push_buffer", static_cast<void(MathEngine::*)(const std::vector<double>&)>(&MathEngine::pushToBuffer))
        .def("push_buffer", static_cast<void(MathEngine::*)(double)>(&MathEngine::pushToBuffer))
        .def("get_buffer", &MathEngine::getBufferData, py::arg("count") = 0)
        .def("clear_buffer", &MathEngine::clearBuffer)
        .def("buffer_size", &MathEngine::getBufferSize);
}
