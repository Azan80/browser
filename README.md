# Minimal Web Browser

A lightweight, cross-platform desktop web browser built with Python, PyQt5, and QtWebEngine. Features a clean interface with essential browsing capabilities including tabs, bookmarks, history, and theme customization.

![Browser Screenshot](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)
![Python Version](https://img.shields.io/badge/Python-3.7%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

### Core Functionality
- **Full Web Rendering**: Chromium-based rendering engine (QtWebEngine) for modern HTML, CSS, and JavaScript support
- **Tab Management**: Multi-tab browsing with easy tab creation, switching, and closing
- **Navigation Controls**: Back, Forward, Reload, and Home buttons
- **Smart URL Bar**: Navigate to URLs or perform web searches directly from the address bar
- **Scrolling & Links**: Full support for scrolling, link clicking, and page interaction

### Enhanced Features
- **📑 Bookmarks**: Save and manage your favorite websites
  - Add bookmarks with keyboard shortcut (Ctrl+D)
  - View all bookmarks (Ctrl+Shift+B)
  - Double-click to navigate to bookmarked pages
  
- **📜 History**: Track your browsing history
  - Automatic history recording (disabled in incognito mode)
  - View recent history (Ctrl+H)
  - Clear history with confirmation
  - Stores last 1000 entries

- **🕶️ Incognito Mode**: Private browsing without saving history or data
  - Toggle with Ctrl+Shift+N
  - Visual indicator in window title
  - No persistent storage while active

- **🌓 Theme Toggle**: Switch between light and dark modes
  - Professional light theme for daytime browsing
  - Eye-friendly dark theme for low-light environments
  - Toggle with Ctrl+Shift+D

### User Interface
- **Clean Layout**: Minimalist design with intuitive controls
- **Responsive**: Resizable window starting at 1200x800 pixels
- **Keyboard Shortcuts**: Quick access to common functions
- **Visual Feedback**: Button states update based on navigation history

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt
```

**Note for macOS users**: If you encounter issues with PyQt5, you may need to install it via Homebrew:
```bash
brew install pyqt5
pip install PyQtWebEngine
```

**Note for Linux users**: You may need to install additional system packages:
```bash
# Ubuntu/Debian
sudo apt-get install python3-pyqt5 python3-pyqt5.qtwebengine

# Fedora
sudo dnf install python3-qt5 python3-qt5-webengine

# Arch
sudo pacman -S python-pyqt5 python-pyqt5-webengine
```

### Step 2: Run the Browser

```bash
# Run from the browser directory
python main.py

# Or make it executable (Unix-like systems)
chmod +x main.py
./main.py
```

## 📖 Usage Guide

### Navigation
- **Enter URL**: Type in the address bar and press Enter
- **Search**: Type search terms in the address bar (uses DuckDuckGo)
- **Go Back**: Click ◄ or use browser's back gesture
- **Go Forward**: Click ► or use browser's forward gesture
- **Reload**: Click ⟳ to refresh the current page
- **Home**: Click ⌂ to return to Google homepage

### Tabs
- **New Tab**: Click the "+" button or press Ctrl+N
- **Close Tab**: Click the "×" on the tab or press Ctrl+W
- **Switch Tabs**: Click on tab headers or use Ctrl+Tab

### Bookmarks
- **Add Bookmark**: Click ★ or press Ctrl+D
- **View Bookmarks**: Menu → Bookmarks → View Bookmarks (Ctrl+Shift+B)
- **Navigate to Bookmark**: Double-click on a bookmark in the list

### History
- **View History**: Menu → History → View History (Ctrl+H)
- **Clear History**: Menu → History → Clear History
- **Navigate from History**: Double-click on a history entry

### Privacy
- **Incognito Mode**: Menu → File → New Incognito Window (Ctrl+Shift+N)
  - Disables history recording
  - Shows "(Incognito)" in window title
  - Data not saved when closing

### Appearance
- **Toggle Theme**: Menu → View → Toggle Dark Mode (Ctrl+Shift+D)
  - Light mode: Clean white interface
  - Dark mode: Easy on the eyes with dark grays

## 🗂️ Data Storage

The browser stores user data in `~/.minimal_browser/`:
- `bookmarks.json`: Saved bookmarks with titles and URLs
- `history.json`: Browsing history with timestamps

Data is automatically saved when:
- Adding bookmarks
- Navigating to new pages (history)
- Closing the browser

**Note**: No data is saved in incognito mode.

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+N` | New Tab |
| `Ctrl+W` | Close Tab |
| `Ctrl+D` | Add Bookmark |
| `Ctrl+Shift+B` | View Bookmarks |
| `Ctrl+H` | View History |
| `Ctrl+Shift+N` | Toggle Incognito Mode |
| `Ctrl+Shift+D` | Toggle Dark Mode |
| `Ctrl+Q` | Quit Browser |

## 🏗️ Architecture

### Project Structure
```
browser/
├── main.py           # Application entry point
├── browser.py        # Main window and UI logic
├── tab.py           # Individual tab widget
├── requirements.txt  # Python dependencies
└── README.md        # This file
```

### Components

**`main.py`**
- Application initialization
- High DPI scaling configuration
- Event loop management

**`browser.py`**
- Main window implementation
- Navigation bar and controls
- Tab management
- Bookmarks and history handling
- Theme management
- Data persistence

**`tab.py`**
- Individual browser tab
- QtWebEngine configuration
- URL handling and validation
- Search query detection

## 🔧 Technical Details

### Technologies
- **Python**: Core programming language
- **PyQt5**: Cross-platform GUI framework
- **QtWebEngine**: Chromium-based web rendering engine

### Features Supported
- ✅ HTML5, CSS3, JavaScript (ES6+)
- ✅ WebGL and Canvas
- ✅ Local Storage and Session Storage
- ✅ Cookies
- ✅ HTTPS/SSL
- ✅ Responsive web design
- ✅ Media playback (audio/video)
- ✅ File downloads
- ✅ Forms and user input

### Security Features
- XSS auditing enabled
- HTTPS preference
- Secure content handling
- Optional incognito mode

## 🎯 Development Roadmap

Future enhancements for post-MVP versions:

- [ ] Download manager
- [ ] Find in page (Ctrl+F)
- [ ] Zoom controls
- [ ] Cookie management
- [ ] Password manager integration
- [ ] Extension support
- [ ] Session recovery
- [ ] Mobile view emulation
- [ ] Developer tools integration
- [ ] Custom search engines
- [ ] Import/export bookmarks

## 🐛 Troubleshooting

### Common Issues

**Issue**: Browser won't start or shows Qt errors
```bash
# Reinstall PyQt5 and QtWebEngine
pip uninstall PyQt5 PyQtWebEngine
pip install PyQt5==5.15.10 PyQtWebEngine==5.15.6
```

**Issue**: Blank page or rendering issues
- Ensure you have an active internet connection
- Try reloading the page (⟳ button)
- Check if the URL is correct

**Issue**: Bookmarks or history not saving
- Check write permissions for `~/.minimal_browser/` directory
- Ensure you're not in incognito mode
- Verify JSON files aren't corrupted

**Issue**: High memory usage
- Close unused tabs
- Clear browsing history
- Restart the browser

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## 👨‍💻 Author

Built with ❤️ using Python and PyQt5.

---

**Note**: This is a minimal viable product (MVP) designed for basic web browsing. For production use or advanced features, consider contributing to established open-source browsers like Firefox, Chromium, or Brave.
