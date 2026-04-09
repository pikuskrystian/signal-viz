from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QDoubleSpinBox
from PyQt6.QtCore import QTimer, Qt
import pyqtgraph as pg
import numpy as np

class RealtimeWidget(QWidget):
    def __init__(self, engine):
        super().__init__()
        self.engine = engine
        self.running = False
        self.sample_count = 0
        self.max_samples = 2000
        self.initUI()
        
    def initUI(self):
        layout = QVBoxLayout(self)
        
        controls = QHBoxLayout()
        self.start_btn = QPushButton("Start")
        self.start_btn.clicked.connect(self.toggle)
        controls.addWidget(self.start_btn)
        
        controls.addWidget(QLabel("Rate (Hz):"))
        self.rate_spin = QDoubleSpinBox()
        self.rate_spin.setRange(1, 1000)
        self.rate_spin.setValue(100)
        controls.addWidget(self.rate_spin)
        
        controls.addWidget(QLabel("Freq:"))
        self.freq_spin = QDoubleSpinBox()
        self.freq_spin.setRange(1, 1000)
        self.freq_spin.setValue(5)
        controls.addWidget(self.freq_spin)
        
        self.clear_btn = QPushButton("Clear")
        self.clear_btn.clicked.connect(self.clear)
        controls.addWidget(self.clear_btn)
        
        layout.addLayout(controls)
        
        self.plot = pg.PlotWidget(title="Real-time Signal")
        self.plot.setLabel('left', 'Value')
        self.plot.setLabel('bottom', 'Sample')
        self.plot.setYRange(-2, 2)
        layout.addWidget(self.plot)
        
        self.curve = self.plot.plot(pen='g')
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        
    def toggle(self):
        if self.running:
            self.timer.stop()
            self.start_btn.setText("Start")
        else:
            self.timer.start(int(1000 / self.rate_spin.value()))
            self.start_btn.setText("Stop")
        self.running = not self.running
        
    def update(self):
        freq = self.freq_spin.value()
        t = self.sample_count / self.rate_spin.value()
        value = np.sin(2 * np.pi * freq * t) + 0.3 * np.random.randn()
        
        if self.engine.engine:
            self.engine.push_to_buffer(value)
            data = self.engine.get_from_buffer(min(self.max_samples, self.engine.engine.getBufferSize()))
        else:
            data = np.random.randn(min(100, self.max_samples)) * 0.5
        
        self.curve.setData(data)
        self.sample_count += 1
        
    def clear(self):
        if self.engine.engine:
            self.engine.engine.clearBuffer()
        self.curve.setData([])
        self.sample_count = 0
