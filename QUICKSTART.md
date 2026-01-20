# Quick Start Guide

## Installation

1. **Install Dependencies** (required only once):
   ```bash
   pip3 install -r requirements.txt
   ```

   Or use the installation script:
   ```bash
   ./install.sh
   ```

2. **Run the Browser**:
   ```bash
   python3 main.py
   ```

## First Time Usage

1. The browser will open with Google as the home page
2. Use the address bar to navigate to any website
3. Use navigation buttons (◄ ► ⟳ ⌂) to control browsing
4. Click the "+" button to open new tabs

## Quick Tips

- **Search**: Just type your query in the address bar (no need for google.com)
- **Bookmark**: Press `Ctrl+D` to save the current page
- **Dark Mode**: Press `Ctrl+Shift+D` to toggle dark theme
- **Incognito**: Press `Ctrl+Shift+N` for private browsing

## Data Location

Your bookmarks and history are stored in:
```
~/.minimal_browser/
```

## Troubleshooting

If you encounter any issues:

1. **Import errors**: Reinstall dependencies
   ```bash
   pip3 uninstall PyQt5 PyQtWebEngine
   pip3 install -r requirements.txt
   ```

2. **Permission errors**: Make sure the script is executable
   ```bash
   chmod +x main.py
   ```

3. **Display issues**: Try running with verbose output
   ```bash
   python3 main.py --verbose
   ```

## Support

For issues and questions, refer to the full README.md file.
