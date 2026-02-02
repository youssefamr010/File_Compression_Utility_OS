import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QFileDialog,
    QLabel, QRadioButton, QHBoxLayout, QTextEdit, QMessageBox,
    QLineEdit, QGroupBox, QComboBox, QSplitter, QProgressBar,
    QFrame, QGridLayout, QSizePolicy
)
from PyQt5.QtGui import QFont, QPixmap, QColor, QPalette, QPainter, QPen, QBrush, QLinearGradient
from PyQt5.QtCore import Qt, QTimer, QRectF

# Ensure these imports match your folder structure
from compressor.text_compressor import compress_text_file
from compressor.binary_compressor import compress_binary_file
from compressor.multi_file_compressor import compress_multiple_files
from decompressor.text_decompressor import decompress_text_file
from decompressor.archive_decompressor import decompress_archive
from utils.stats import calculate_compression_ratio