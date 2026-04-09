import pyqtgraph as pg
from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QTabWidget, QVBoxLayout, QPushButton, QLabel
from PyQt6.QtCore import QTimer
from widgets.fft_widget import FFTWidget
from widgets.realtime_widget import RealtimeWidget
from widgets.custom_fn_widget import CustomFnWidget
from engine import SignalEngine

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SignalViz")
        self.setGeometry(100, 100, 1200, 800)
        
        self.engine = SignalEngine()
        
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        
        self.fft_widget = FFTWidget(self.engine)
        self.tabs.addTab(self.fft_widget, "FFT Spectrum")
        
        self.realtime_widget = RealtimeWidget(self.engine)
        self.tabs.addTab(self.realtime_widget, "Real-time")
        
        self.custom_widget = CustomFnWidget(self.engine)
        self.tabs.addTab(self.custom_widget, "Custom Function")
        
        status_layout = QHBoxLayout()
        status_layout.addWidget(QLabel("Engine: " + ("C++" if self.engine.engine else "Python (fallback)")))
        self.status_label = QLabel("Ready")
        status_layout.addWidget(self.status_label)
        layout.addLayout(status_layout)
        
    def setStatus(self, text: str):
        self.status_label.setText(text)
