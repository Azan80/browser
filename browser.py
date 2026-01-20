"""
Main Browser Window
Handles the main UI, navigation controls, tabs, and browser features.
"""

import json
import os
from datetime import datetime
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QPushButton, QLineEdit, QTabWidget, QAction,
    QMenu, QDialog, QListWidget, QLabel, QMessageBox
)
from PyQt5.QtCore import Qt, QUrl, QSize
from PyQt5.QtGui import QIcon, QKeySequence
from tab import BrowserTab


class BrowserWindow(QMainWindow):
    """Main browser window with navigation and tab management."""
    
    def __init__(self):
        """Initialize the browser window."""
        super().__init__()
        
        # Window configuration
        self.setWindowTitle("Minimal Browser")
        self.setGeometry(100, 100, 1200, 800)
        
        # Browser data storage
        self.bookmarks = []
        self.history = []
        self.incognito_mode = False
        self.dark_mode = False
        
        # Load saved data
        self._load_data()
        
        # Setup UI
        self._create_ui()
        self._create_menu_bar()
        self._apply_theme()
        
        # Open initial tab with home page
        self.add_new_tab(QUrl("https://www.google.com"))
        
    def _create_ui(self):
        """Create the main user interface."""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Navigation bar
        nav_bar = self._create_navigation_bar()
        main_layout.addLayout(nav_bar)
        
        # Tab widget
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.setMovable(True)
        self.tabs.setDocumentMode(True)
        self.tabs.tabCloseRequested.connect(self._close_tab)
        self.tabs.currentChanged.connect(self._on_tab_changed)
        
        # Add "+" button for new tab
        self.tabs.setCornerWidget(self._create_new_tab_button(), Qt.TopRightCorner)
        
        main_layout.addWidget(self.tabs)
        
    def _create_navigation_bar(self):
        """Create the navigation bar with controls."""
        nav_layout = QHBoxLayout()
        nav_layout.setContentsMargins(5, 5, 5, 5)
        nav_layout.setSpacing(5)
        
        # Back button
        self.back_btn = QPushButton("◄")
        self.back_btn.setFixedSize(35, 35)
        self.back_btn.setToolTip("Go Back")
        self.back_btn.clicked.connect(self._navigate_back)
        nav_layout.addWidget(self.back_btn)
        
        # Forward button
        self.forward_btn = QPushButton("►")
        self.forward_btn.setFixedSize(35, 35)
        self.forward_btn.setToolTip("Go Forward")
        self.forward_btn.clicked.connect(self._navigate_forward)
        nav_layout.addWidget(self.forward_btn)
        
        # Reload button
        self.reload_btn = QPushButton("⟳")
        self.reload_btn.setFixedSize(35, 35)
        self.reload_btn.setToolTip("Reload Page")
        self.reload_btn.clicked.connect(self._reload_page)
        nav_layout.addWidget(self.reload_btn)
        
        # Home button
        self.home_btn = QPushButton("⌂")
        self.home_btn.setFixedSize(35, 35)
        self.home_btn.setToolTip("Go Home")
        self.home_btn.clicked.connect(self._navigate_home)
        nav_layout.addWidget(self.home_btn)
        
        # URL bar
        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("Enter URL or search...")
        self.url_bar.returnPressed.connect(self._navigate_to_url)
        nav_layout.addWidget(self.url_bar)
        
        # Bookmark button
        self.bookmark_btn = QPushButton("★")
        self.bookmark_btn.setFixedSize(35, 35)
        self.bookmark_btn.setToolTip("Add Bookmark")
        self.bookmark_btn.clicked.connect(self._add_bookmark)
        nav_layout.addWidget(self.bookmark_btn)
        
        return nav_layout
        
    def _create_new_tab_button(self):
        """Create the new tab button."""
        btn = QPushButton("+")
        btn.setFixedSize(30, 30)
        btn.setToolTip("New Tab")
        btn.clicked.connect(lambda: self.add_new_tab())
        return btn
        
    def _create_menu_bar(self):
        """Create the menu bar with various options."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        new_tab_action = QAction("New Tab", self)
        new_tab_action.setShortcut(QKeySequence.New)
        new_tab_action.triggered.connect(lambda: self.add_new_tab())
        file_menu.addAction(new_tab_action)
        
        new_incognito_action = QAction("New Incognito Window", self)
        new_incognito_action.setShortcut("Ctrl+Shift+N")
        new_incognito_action.triggered.connect(self._toggle_incognito)
        file_menu.addAction(new_incognito_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.setShortcut(QKeySequence.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Bookmarks menu
        bookmarks_menu = menubar.addMenu("Bookmarks")
        
        add_bookmark_action = QAction("Add Bookmark", self)
        add_bookmark_action.setShortcut("Ctrl+D")
        add_bookmark_action.triggered.connect(self._add_bookmark)
        bookmarks_menu.addAction(add_bookmark_action)
        
        view_bookmarks_action = QAction("View Bookmarks", self)
        view_bookmarks_action.setShortcut("Ctrl+Shift+B")
        view_bookmarks_action.triggered.connect(self._show_bookmarks)
        bookmarks_menu.addAction(view_bookmarks_action)
        
        # History menu
        history_menu = menubar.addMenu("History")
        
        view_history_action = QAction("View History", self)
        view_history_action.setShortcut("Ctrl+H")
        view_history_action.triggered.connect(self._show_history)
        history_menu.addAction(view_history_action)
        
        clear_history_action = QAction("Clear History", self)
        clear_history_action.triggered.connect(self._clear_history)
        history_menu.addAction(clear_history_action)
        
        # View menu
        view_menu = menubar.addMenu("View")
        
        toggle_theme_action = QAction("Toggle Dark Mode", self)
        toggle_theme_action.setShortcut("Ctrl+Shift+D")
        toggle_theme_action.triggered.connect(self._toggle_theme)
        view_menu.addAction(toggle_theme_action)
        
    def add_new_tab(self, url=None):
        """
        Add a new browser tab.
        
        Args:
            url (QUrl, optional): URL to load in the new tab
        """
        if url is None or not isinstance(url, QUrl):
            url = QUrl("https://www.google.com")
        
        # Create new tab
        browser_tab = BrowserTab()
        
        # Connect signals
        browser_tab.url_changed_signal.connect(self._update_url_bar)
        browser_tab.title_changed_signal.connect(self._update_tab_title)
        
        # Add tab to widget
        index = self.tabs.addTab(browser_tab, "New Tab")
        self.tabs.setCurrentIndex(index)
        
        # Navigate to URL
        browser_tab.navigate_to_url(url.toString())
        
    def _close_tab(self, index):
        """Close a tab at the specified index."""
        if self.tabs.count() > 1:
            self.tabs.removeTab(index)
        else:
            self.close()
            
    def _on_tab_changed(self, index):
        """Handle tab change event."""
        if index >= 0:
            current_tab = self.tabs.currentWidget()
            if current_tab:
                self._update_url_bar(current_tab.url())
                self._update_navigation_buttons()
                
    def _navigate_back(self):
        """Navigate back in current tab."""
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.back()
            
    def _navigate_forward(self):
        """Navigate forward in current tab."""
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.forward()
            
    def _reload_page(self):
        """Reload current page."""
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.reload()
            
    def _navigate_home(self):
        """Navigate to home page."""
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.navigate_to_url("https://www.google.com")
            
    def _navigate_to_url(self):
        """Navigate to URL entered in URL bar."""
        url = self.url_bar.text()
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.navigate_to_url(url)
            
    def _update_url_bar(self, url):
        """Update URL bar with current URL."""
        if self.tabs.currentWidget():
            self.url_bar.setText(url.toString())
            self._update_navigation_buttons()
            self._add_to_history(url.toString())
            
    def _update_tab_title(self, title):
        """Update tab title."""
        index = self.tabs.currentIndex()
        if title:
            self.tabs.setTabText(index, title[:30] + "..." if len(title) > 30 else title)
        else:
            self.tabs.setTabText(index, "New Tab")
            
    def _update_navigation_buttons(self):
        """Update navigation button states."""
        current_tab = self.tabs.currentWidget()
        if current_tab:
            self.back_btn.setEnabled(current_tab.history().canGoBack())
            self.forward_btn.setEnabled(current_tab.history().canGoForward())
            
    def _add_bookmark(self):
        """Add current page to bookmarks."""
        current_tab = self.tabs.currentWidget()
        if current_tab:
            url = current_tab.url().toString()
            title = current_tab.title() or url
            
            bookmark = {
                "title": title,
                "url": url,
                "timestamp": datetime.now().isoformat()
            }
            
            if bookmark not in self.bookmarks:
                self.bookmarks.append(bookmark)
                self._save_data()
                QMessageBox.information(self, "Bookmark Added", f"Added '{title}' to bookmarks")
                
    def _show_bookmarks(self):
        """Show bookmarks dialog."""
        dialog = QDialog(self)
        dialog.setWindowTitle("Bookmarks")
        dialog.setGeometry(200, 200, 600, 400)
        
        layout = QVBoxLayout(dialog)
        
        label = QLabel("Your Bookmarks:")
        layout.addWidget(label)
        
        bookmarks_list = QListWidget()
        for bookmark in self.bookmarks:
            bookmarks_list.addItem(f"{bookmark['title']} - {bookmark['url']}")
        
        bookmarks_list.itemDoubleClicked.connect(
            lambda item: self._navigate_to_bookmark(item.text().split(" - ")[-1])
        )
        layout.addWidget(bookmarks_list)
        
        dialog.exec_()
        
    def _navigate_to_bookmark(self, url):
        """Navigate to a bookmarked URL."""
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.navigate_to_url(url)
            
    def _add_to_history(self, url):
        """Add URL to browsing history."""
        if not self.incognito_mode and url:
            history_entry = {
                "url": url,
                "timestamp": datetime.now().isoformat()
            }
            self.history.append(history_entry)
            
            # Keep only last 1000 entries
            if len(self.history) > 1000:
                self.history = self.history[-1000:]
                
            self._save_data()
            
    def _show_history(self):
        """Show browsing history dialog."""
        dialog = QDialog(self)
        dialog.setWindowTitle("History")
        dialog.setGeometry(200, 200, 600, 400)
        
        layout = QVBoxLayout(dialog)
        
        label = QLabel("Browsing History:")
        layout.addWidget(label)
        
        history_list = QListWidget()
        for entry in reversed(self.history[-100:]):  # Show last 100 entries
            timestamp = datetime.fromisoformat(entry['timestamp']).strftime("%Y-%m-%d %H:%M:%S")
            history_list.addItem(f"{timestamp} - {entry['url']}")
        
        history_list.itemDoubleClicked.connect(
            lambda item: self._navigate_to_bookmark(item.text().split(" - ", 2)[-1])
        )
        layout.addWidget(history_list)
        
        dialog.exec_()
        
    def _clear_history(self):
        """Clear browsing history."""
        reply = QMessageBox.question(
            self, "Clear History", 
            "Are you sure you want to clear all browsing history?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.history = []
            self._save_data()
            QMessageBox.information(self, "History Cleared", "Browsing history has been cleared")
            
    def _toggle_incognito(self):
        """Toggle incognito mode."""
        self.incognito_mode = not self.incognito_mode
        status = "enabled" if self.incognito_mode else "disabled"
        window_title = "Minimal Browser (Incognito)" if self.incognito_mode else "Minimal Browser"
        self.setWindowTitle(window_title)
        QMessageBox.information(self, "Incognito Mode", f"Incognito mode {status}")
        
    def _toggle_theme(self):
        """Toggle between dark and light theme."""
        self.dark_mode = not self.dark_mode
        self._apply_theme()
        
    def _apply_theme(self):
        """Apply the current theme."""
        if self.dark_mode:
            # Dark theme
            self.setStyleSheet("""
                QMainWindow {
                    background-color: #1e1e1e;
                }
                QWidget {
                    background-color: #2d2d2d;
                    color: #ffffff;
                }
                QPushButton {
                    background-color: #3c3c3c;
                    color: #ffffff;
                    border: 1px solid #4c4c4c;
                    border-radius: 4px;
                    padding: 5px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #4c4c4c;
                }
                QPushButton:disabled {
                    background-color: #2d2d2d;
                    color: #666666;
                }
                QLineEdit {
                    background-color: #3c3c3c;
                    color: #ffffff;
                    border: 1px solid #4c4c4c;
                    border-radius: 4px;
                    padding: 5px;
                    font-size: 13px;
                }
                QTabWidget::pane {
                    border: none;
                    background-color: #2d2d2d;
                }
                QTabBar::tab {
                    background-color: #3c3c3c;
                    color: #ffffff;
                    padding: 8px 16px;
                    border: 1px solid #4c4c4c;
                    border-bottom: none;
                    border-top-left-radius: 4px;
                    border-top-right-radius: 4px;
                }
                QTabBar::tab:selected {
                    background-color: #2d2d2d;
                }
                QMenuBar {
                    background-color: #2d2d2d;
                    color: #ffffff;
                }
                QMenuBar::item:selected {
                    background-color: #3c3c3c;
                }
                QMenu {
                    background-color: #2d2d2d;
                    color: #ffffff;
                    border: 1px solid #4c4c4c;
                }
                QMenu::item:selected {
                    background-color: #3c3c3c;
                }
            """)
        else:
            # Light theme
            self.setStyleSheet("""
                QMainWindow {
                    background-color: #f5f5f5;
                }
                QWidget {
                    background-color: #ffffff;
                    color: #000000;
                }
                QPushButton {
                    background-color: #e0e0e0;
                    color: #000000;
                    border: 1px solid #cccccc;
                    border-radius: 4px;
                    padding: 5px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #d0d0d0;
                }
                QPushButton:disabled {
                    background-color: #f5f5f5;
                    color: #999999;
                }
                QLineEdit {
                    background-color: #ffffff;
                    color: #000000;
                    border: 1px solid #cccccc;
                    border-radius: 4px;
                    padding: 5px;
                    font-size: 13px;
                }
                QTabWidget::pane {
                    border: none;
                    background-color: #ffffff;
                }
                QTabBar::tab {
                    background-color: #e0e0e0;
                    color: #000000;
                    padding: 8px 16px;
                    border: 1px solid #cccccc;
                    border-bottom: none;
                    border-top-left-radius: 4px;
                    border-top-right-radius: 4px;
                }
                QTabBar::tab:selected {
                    background-color: #ffffff;
                }
                QMenuBar {
                    background-color: #ffffff;
                    color: #000000;
                }
                QMenuBar::item:selected {
                    background-color: #e0e0e0;
                }
                QMenu {
                    background-color: #ffffff;
                    color: #000000;
                    border: 1px solid #cccccc;
                }
                QMenu::item:selected {
                    background-color: #e0e0e0;
                }
            """)
            
    def _get_data_directory(self):
        """Get or create the browser data directory."""
        data_dir = os.path.join(os.path.expanduser("~"), ".minimal_browser")
        os.makedirs(data_dir, exist_ok=True)
        return data_dir
        
    def _load_data(self):
        """Load bookmarks and history from disk."""
        data_dir = self._get_data_directory()
        
        # Load bookmarks
        bookmarks_file = os.path.join(data_dir, "bookmarks.json")
        if os.path.exists(bookmarks_file):
            try:
                with open(bookmarks_file, 'r') as f:
                    self.bookmarks = json.load(f)
            except:
                self.bookmarks = []
                
        # Load history
        history_file = os.path.join(data_dir, "history.json")
        if os.path.exists(history_file):
            try:
                with open(history_file, 'r') as f:
                    self.history = json.load(f)
            except:
                self.history = []
                
    def _save_data(self):
        """Save bookmarks and history to disk."""
        if self.incognito_mode:
            return
            
        data_dir = self._get_data_directory()
        
        # Save bookmarks
        bookmarks_file = os.path.join(data_dir, "bookmarks.json")
        with open(bookmarks_file, 'w') as f:
            json.dump(self.bookmarks, f, indent=2)
            
        # Save history
        history_file = os.path.join(data_dir, "history.json")
        with open(history_file, 'w') as f:
            json.dump(self.history, f, indent=2)
            
    def closeEvent(self, event):
        """Handle window close event."""
        self._save_data()
        event.accept()
