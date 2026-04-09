#include "signal_gen.h"
#include <cmath>
#include <random>
#include <sstream>
#include <regex>

double SignalGenerator::sine(double freq, double amp, double phase, double t) {
    return amp * std::sin(2.0 * M_PI * freq * t + phase);
}

double SignalGenerator::cosine(double freq, double amp, double phase, double t) {
    return amp * std::cos(2.0 * M_PI * freq * t + phase);
}

double SignalGenerator::square(double freq, double amp, double phase, double t) {
    return amp * (std::sin(2.0 * M_PI * freq * t + phase) >= 0 ? 1.0 : -1.0);
}

double SignalGenerator::sawtooth(double freq, double amp, double phase, double t) {
    double val = std::fmod(freq * t + phase / (2.0 * M_PI), 1.0);
    return amp * (2.0 * val - 1.0);
}

double SignalGenerator::noise(double amp) {
    static std::random_device rd;
    static std::mt19937 gen(rd());
    static std::uniform_real_distribution<> dis(-1.0, 1.0);
    return amp * dis(gen);
}

std::vector<double> SignalGenerator::generate(WaveType type, double frequency,
                                              double amplitude, double phase,
                                              double duration, double sampleRate) {
    size_t numSamples = static_cast<size_t>(duration * sampleRate);
    std::vector<double> result(numSamples);
    
    std::function<double(double)> func;
    switch (type) {
        case WaveType::SINE:      func = [&](double t) { return sine(frequency, amplitude, phase, t); }; break;
        case WaveType::COSINE:    func = [&](double t) { return cosine(frequency, amplitude, phase, t); }; break;
        case WaveType::SQUARE:    func = [&](double t) { return square(frequency, amplitude, phase, t); }; break;
        case WaveType::SAWTOOTH:  func = [&](double t) { return sawtooth(frequency, amplitude, phase, t); }; break;
        case WaveType::NOISE:     func = [&](double t) { return noise(amplitude); }; break;
    }
    
    for (size_t i = 0; i < numSamples; ++i) {
        double t = static_cast<double>(i) / sampleRate;
        result[i] = func(t);
    }
    
    return result;
}

std::string replaceMathFunctions(const std::string& expr) {
    std::string result = expr;
    result = std::regex_replace(result, std::regex("sin\\("), "std::sin(");
    result = std::regex_replace(result, std::regex("cos\\("), "std::cos(");
    result = std::regex_replace(result, std::regex("tan\\("), "std::tan(");
    result = std::regex_replace(result, std::regex("sqrt\\("), "std::sqrt(");
    result = std::regex_replace(result, std::regex("exp\\("), "std::exp(");
    result = std::regex_replace(result, std::regex("log\\("), "std::log(");
    result = std::regex_replace(result, std::regex("abs\\("), "std::abs(");
    result = std::regex_replace(result, std::regex("pow\\("), "std::pow(");
    result = std::regex_replace(result, std::regex("PI"), "(3.14159265358979)");
    return result;
}

double evaluateUserFunction(const std::string& expr, double t) {
    static const std::regex var_pattern("t");
    std::string eval_expr = std::regex_replace(expr, var_pattern, "(" + std::to_string(t) + ")");
    eval_expr = replaceMathFunctions(eval_expr);
    
    if (eval_expr.find("t") != std::string::npos) {
        size_t pos = eval_expr.find("t");
        while (pos != std::string::npos) {
            bool is_word_char = (pos > 0 && std::isalnum(eval_expr[pos-1])) ||
                                (pos + 1 < eval_expr.size() && std::isalnum(eval_expr[pos+1]));
            if (!is_word_char) {
                eval_expr.replace(pos, 1, "(" + std::to_string(t) + ")");
                pos += std::to_string(t).size() + 2;
            } else {
                ++pos;
            }
            pos = eval_expr.find("t", pos);
        }
    }
    
    std::istringstream iss(eval_expr);
    double result = 0;
    char op = '+';
    double value;
    
    while (iss >> value) {
        if (op == '+') result += value;
        else result -= value;
        iss >> op;
    }
    
    return result;
}

std::vector<double> SignalGenerator::customFunction(const std::string& expression,
                                                    double duration, double sampleRate) {
    size_t numSamples = static_cast<size_t>(duration * sampleRate);
    std::vector<double> result(numSamples);
    
    for (size_t i = 0; i < numSamples; ++i) {
        double t = static_cast<double>(i) / sampleRate;
        result[i] = evaluateUserFunction(expression, t);
    }
    
    return result;
}
