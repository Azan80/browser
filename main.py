#!/usr/bin/env python3
"""
Minimal Web Browser - Entry Point
A lightweight, cross-platform web browser built with PyQt5 and QtWebEngine.
"""

import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from browser import BrowserWindow

def main():
    """Initialize and run the browser application."""
    # Enable high DPI scaling for better display on modern screens
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    app = QApplication(sys.argv)
    app.setApplicationName("Minimal Browser")
    app.setOrganizationName("MinimalBrowser")
    
    # Create and show the main browser window
    window = BrowserWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
