"""
Browser Tab Widget
Handles individual browser tabs with web view and state management.
"""

from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEngineSettings
from PyQt5.QtCore import QUrl, pyqtSignal


class BrowserTab(QWebEngineView):
    """Individual browser tab with web rendering capabilities."""
    
    # Signals for communication with parent window
    url_changed_signal = pyqtSignal(QUrl)
    title_changed_signal = pyqtSignal(str)
    
    def __init__(self, parent=None):
        """Initialize a new browser tab."""
        super().__init__(parent)
        
        # Configure web engine settings
        self._configure_settings()
        
        # Connect signals
        self.urlChanged.connect(self._on_url_changed)
        self.titleChanged.connect(self._on_title_changed)
        self.loadFinished.connect(self._on_load_finished)
        
    def _configure_settings(self):
        """Configure web engine settings for optimal browsing."""
        settings = self.settings()
        
        # Enable essential features
        settings.setAttribute(QWebEngineSettings.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.PluginsEnabled, True)
        settings.setAttribute(QWebEngineSettings.LocalStorageEnabled, True)
        settings.setAttribute(QWebEngineSettings.LocalContentCanAccessRemoteUrls, True)
        
        # Enable additional features for better compatibility
        settings.setAttribute(QWebEngineSettings.AutoLoadImages, True)
        settings.setAttribute(QWebEngineSettings.JavascriptCanOpenWindows, True)
        settings.setAttribute(QWebEngineSettings.JavascriptCanAccessClipboard, True)
        settings.setAttribute(QWebEngineSettings.LinksIncludedInFocusChain, True)
        settings.setAttribute(QWebEngineSettings.LocalContentCanAccessFileUrls, True)
        settings.setAttribute(QWebEngineSettings.XSSAuditingEnabled, True)
        settings.setAttribute(QWebEngineSettings.SpatialNavigationEnabled, False)
        settings.setAttribute(QWebEngineSettings.HyperlinkAuditingEnabled, False)
        settings.setAttribute(QWebEngineSettings.ScrollAnimatorEnabled, True)
        settings.setAttribute(QWebEngineSettings.ErrorPageEnabled, True)
        settings.setAttribute(QWebEngineSettings.PluginsEnabled, True)
        settings.setAttribute(QWebEngineSettings.FullScreenSupportEnabled, True)
        settings.setAttribute(QWebEngineSettings.ScreenCaptureEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebGLEnabled, True)
        settings.setAttribute(QWebEngineSettings.Accelerated2dCanvasEnabled, True)
        settings.setAttribute(QWebEngineSettings.AutoLoadIconsForPage, True)
        settings.setAttribute(QWebEngineSettings.TouchIconsEnabled, True)
        settings.setAttribute(QWebEngineSettings.FocusOnNavigationEnabled, True)
        settings.setAttribute(QWebEngineSettings.PrintElementBackgrounds, True)
        settings.setAttribute(QWebEngineSettings.AllowRunningInsecureContent, False)
        settings.setAttribute(QWebEngineSettings.AllowGeolocationOnInsecureOrigins, False)
        settings.setAttribute(QWebEngineSettings.AllowWindowActivationFromJavaScript, True)
        settings.setAttribute(QWebEngineSettings.ShowScrollBars, True)
        
    def _on_url_changed(self, url):
        """Emit signal when URL changes."""
        self.url_changed_signal.emit(url)
        
    def _on_title_changed(self, title):
        """Emit signal when page title changes."""
        self.title_changed_signal.emit(title)
        
    def _on_load_finished(self, success):
        """Handle page load completion."""
        if not success:
            print(f"Failed to load: {self.url().toString()}")
    
    def navigate_to_url(self, url_string):
        """
        Navigate to the specified URL.
        
        Args:
            url_string (str): URL to navigate to
        """
        # Ensure URL has a scheme
        if not url_string.startswith(('http://', 'https://', 'file://')):
            # Check if it looks like a search query
            if ' ' in url_string or '.' not in url_string:
                # Use DuckDuckGo for search
                url_string = f"https://duckduckgo.com/?q={url_string}"
            else:
                # Assume it's a domain and add https
                url_string = f"https://{url_string}"
        
        self.setUrl(QUrl(url_string))
