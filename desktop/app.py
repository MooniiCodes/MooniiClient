import sys
import os
from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile, QWebEnginePage

# Windows-specific fix for taskbar icon
if sys.platform == "win32":
    import ctypes
    myappid = 'org.moonii.desktop.1.0' # arbitrary string
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

class MooniiDesktop(QMainWindow):
    def __init__(self):
        super().__init__()

        # Window Configuration
        self.setWindowTitle("Moonii")
        self.resize(1280, 800)
        
        # Set the window icon
        # When bundled, the icon will be in the same directory as the script
        base_dir = os.path.dirname(os.path.abspath(__file__))
        icon_path = os.path.join(base_dir, "icon.png")
        
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        else:
            # Fallback for development if run from the desktop/ folder
            dev_icon_path = os.path.join(base_dir, "..", "icon.png")
            if os.path.exists(dev_icon_path):
                self.setWindowIcon(QIcon(dev_icon_path))

        # Create the Browser widget
        self.browser = QWebEngineView()

        # Setup Persistence (Cookies, Cache, etc.)
        storage_path = os.path.join(os.getcwd(), "moonii_data")
        if not os.path.exists(storage_path):
            os.makedirs(storage_path)

        # Create a persistent profile
        # Parent it to the Window (self) so it outlives the browser widget
        self.profile = QWebEngineProfile("MooniiProfile", self)
        self.profile.setPersistentStoragePath(storage_path)
        self.profile.setPersistentCookiesPolicy(QWebEngineProfile.PersistentCookiesPolicy.AllowPersistentCookies)
        
        # Explicitly keep a reference to the page
        self.web_page = QWebEnginePage(self.profile, self.browser)
        self.browser.setPage(self.web_page)

        # Load the Moonii production URL
        self.browser.setUrl(QUrl("https://moonii.org/"))

        self.setCentralWidget(self.browser)

    def closeEvent(self, event):
        # Clean up the browser and page before the profile is destroyed
        # This prevents the "Release of profile requested but WebEnginePage still not deleted" warning
        self.browser.setPage(None)
        self.web_page.deleteLater()
        super().closeEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MooniiDesktop()
    window.show()
    sys.exit(app.exec())
