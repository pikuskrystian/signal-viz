from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QDoubleSpinBox
import pyqtgraph as pg
import numpy as np

class CustomFnWidget(QWidget):
    def __init__(self, engine):
        super().__init__()
        self.engine = engine
        self.initUI()
        
    def initUI(self):
        layout = QVBoxLayout(self)
        
        controls = QHBoxLayout()
        controls.addWidget(QLabel("f(t) ="))
        self.expr_input = QLineEdit()
        self.expr_input.setText("sin(2*pi*10*t) + 0.5*sin(2*pi*50*t)")
        self.expr_input.setMinimumWidth(400)
        controls.addWidget(self.expr_input)
        
        controls.addWidget(QLabel("Duration:"))
        self.duration_spin = QDoubleSpinBox()
        self.duration_spin.setRange(0.001, 10)
        self.duration_spin.setValue(1.0)
        self.duration_spin.setSuffix(" s")
        controls.addWidget(self.duration_spin)
        
        self.plot_btn = QPushButton("Plot")
        self.plot_btn.clicked.connect(self.plot_function)
        controls.addWidget(self.plot_btn)
        
        layout.addLayout(controls)
        
        self.signal_plot = pg.PlotWidget(title="Custom Function - Signal")
        self.signal_plot.setLabel('left', 'f(t)')
        self.signal_plot.setLabel('bottom', 'Time', 's')
        layout.addWidget(self.signal_plot)
        
        self.fft_plot = pg.PlotWidget(title="Custom Function - FFT")
        self.fft_plot.setLabel('left', 'Magnitude')
        self.fft_plot.setLabel('bottom', 'Frequency', 'Hz')
        layout.addWidget(self.fft_plot)
        
        help_label = QLabel("Available: sin, cos, tan, sqrt, exp, log, abs, pow, pi, e, t")
        layout.addWidget(help_label)
        
    def plot_function(self):
        expr = self.expr_input.text()
        duration = self.duration_spin.value()
        
        try:
            signal = self.engine.generate_custom(expr, duration)
            fft = self.engine.compute_fft()
            freqs = self.engine.get_frequencies()
            
            self.signal_plot.clear()
            t = np.linspace(0, duration, len(signal))
            self.signal_plot.plot(t, signal, pen='b')
            
            self.fft_plot.clear()
            self.fft_plot.plot(freqs, fft, pen='r')
            
        except Exception as e:
            self.signal_plot.clear()
            self.signal_plot.setTitle(f"Error: {e}")
