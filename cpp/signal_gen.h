#pragma once
#include <vector>
#include <functional>

class SignalGenerator {
public:
    enum class WaveType { SINE, COSINE, SQUARE, SAWTOOTH, NOISE };
    
    static std::vector<double> generate(WaveType type, double frequency, 
                                         double amplitude, double phase,
                                         double duration, double sampleRate);
    static std::vector<double> customFunction(const std::string& expression,
                                              double duration, double sampleRate);
    
private:
    static double sine(double freq, double amp, double phase, double t);
    static double cosine(double freq, double amp, double phase, double t);
    static double square(double freq, double amp, double phase, double t);
    static double sawtooth(double freq, double amp, double phase, double t);
    static double noise(double amp);
};

std::string parseUserFunction(const std::string& expr, double t);
double evaluateUserFunction(const std::string& expr, double t);
