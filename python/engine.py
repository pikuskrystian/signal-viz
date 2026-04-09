import sys
import numpy as np

try:
    import math_engine
    HAS_CPP = True
except ImportError:
    HAS_CPP = False
    print("Warning: C++ module not available. Run: python setup.py build_ext --inplace")


class SignalEngine:
    def __init__(self, buffer_size: int = 4096):
        self.engine = math_engine.MathEngine(buffer_size) if HAS_CPP else None
        self.sample_rate = 44100
        self._last_signal = np.array([])
        self._last_fft = np.array([])
        
    def generate_signal(self, wave_type: str, frequency: float, amplitude: float = 1.0,
                       phase: float = 0.0, duration: float = 1.0, sample_rate: float = 44100):
        self.sample_rate = sample_rate
        if self.engine:
            self.engine.generate_signal(wave_type, frequency, amplitude, phase, duration, sample_rate)
            self._last_signal = np.array(self.engine.get_signal())
        else:
            t = np.linspace(0, duration, int(duration * sample_rate))
            if wave_type == "sine":
                self._last_signal = amplitude * np.sin(2 * np.pi * frequency * t + phase)
            elif wave_type == "cosine":
                self._last_signal = amplitude * np.cos(2 * np.pi * frequency * t + phase)
            elif wave_type == "square":
                self._last_signal = amplitude * np.sign(np.sin(2 * np.pi * frequency * t + phase))
            elif wave_type == "sawtooth":
                self._last_signal = amplitude * (2 * (frequency * t + phase / (2*np.pi)) % 1 - 1)
            elif wave_type == "noise":
                self._last_signal = amplitude * np.random.uniform(-1, 1, len(t))
        return self._last_signal
    
    def generate_custom(self, expression: str, duration: float = 1.0, sample_rate: float = 44100):
        self.sample_rate = sample_rate
        if self.engine:
            self.engine.generate_custom(expression, duration, sample_rate)
            self._last_signal = np.array(self.engine.get_signal())
        else:
            t = np.linspace(0, duration, int(duration * sample_rate))
            safe_dict = {
                't': t, 'sin': np.sin, 'cos': np.cos, 'tan': np.tan,
                'sqrt': np.sqrt, 'exp': np.exp, 'log': np.log, 'abs': np.abs,
                'pi': np.pi, 'PI': np.pi, 'e': np.e, 'pow': np.power
            }
            self._last_signal = eval(expression, {"__builtins__": {}}, safe_dict)
        return self._last_signal
    
    def compute_fft(self, use_window: bool = True) -> np.ndarray:
        if self.engine:
            self._last_fft = np.array(self.engine.compute_fft(use_window))
        else:
            signal = self._last_signal
            if use_window and len(signal) > 0:
                window = np.hanning(len(signal))
                signal = signal * window
            n = len(signal) // 2
            fft_vals = np.fft.fft(signal)[:n]
            self._last_fft = np.abs(fft_vals) * 2.0 / n
        return self._last_fft
    
    def get_frequencies(self) -> np.ndarray:
        n = len(self._last_signal) // 2
        return np.fft.fftfreq(len(self._last_signal), 1.0 / self.sample_rate)[:n]
    
    def push_to_buffer(self, data):
        if self.engine:
            self.engine.push_buffer(data)
        raise NotImplementedError("Buffer only available with C++ engine")
    
    def get_from_buffer(self, count: int = 0) -> np.ndarray:
        if self.engine:
            return np.array(self.engine.get_buffer(count))
        raise NotImplementedError("Buffer only available with C++ engine")
    
    @property
    def signal(self) -> np.ndarray:
        return self._last_signal
    
    @property
    def fft(self) -> np.ndarray:
        return self._last_fft
