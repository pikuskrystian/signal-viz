from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QDoubleSpinBox, QPushButton
from PyQt6.QtCore import Qt
import pyqtgraph as pg
import numpy as np

class FFTWidget(QWidget):
    def __init__(self, engine):
        super().__init__()
        self.engine = engine
        self.initUI()
        
    def initUI(self):
        layout = QVBoxLayout(self)
        
        controls = QHBoxLayout()
        controls.addWidget(QLabel("Wave:"))
        self.wave_combo = QComboBox()
        self.wave_combo.addItems(["sine", "cosine", "square", "sawtooth", "noise"])
        controls.addWidget(self.wave_combo)
        
        controls.addWidget(QLabel("Freq (Hz):"))
        self.freq_spin = QDoubleSpinBox()
        self.freq_spin.setRange(1, 20000)
        self.freq_spin.setValue(440)
        controls.addWidget(self.freq_spin)
        
        controls.addWidget(QLabel("Amp:"))
        self.amp_spin = QDoubleSpinBox()
        self.amp_spin.setRange(0.01, 10)
        self.amp_spin.setValue(1.0)
        controls.addWidget(self.amp_spin)
        
        self.generate_btn = QPushButton("Generate & FFT")
        self.generate_btn.clicked.connect(self.generate_and_plot)
        controls.addWidget(self.generate_btn)
        layout.addLayout(controls)
        
        self.signal_plot = pg.PlotWidget(title="Signal")
        self.signal_plot.setLabel('left', 'Amplitude')
        self.signal_plot.setLabel('bottom', 'Time', 's')
        layout.addWidget(self.signal_plot)
        
        self.fft_plot = pg.PlotWidget(title="FFT Spectrum")
        self.fft_plot.setLabel('left', 'Magnitude')
        self.fft_plot.setLabel('bottom', 'Frequency', 'Hz')
        layout.addWidget(self.fft_plot)
        
    def generate_and_plot(self):
        wave = self.wave_combo.currentText()
        freq = self.freq_spin.value()
        amp = self.amp_spin.value()
        
        signal = self.engine.generate_signal(wave, freq, amp, duration=0.01)
        fft = self.engine.compute_fft()
        freqs = self.engine.get_frequencies()
        
        self.signal_plot.clear()
        t = np.linspace(0, 0.01, len(signal))
        self.signal_plot.plot(t, signal, pen='b')
        
        self.fft_plot.clear()
        self.fft_plot.plot(freqs, fft, pen='r')
