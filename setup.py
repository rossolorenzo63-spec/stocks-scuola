"""
This script uses 'py2app' to build a standalone macOS (.app) bundle.

You must run this from your terminal:
1. Make sure it's executable: chmod +x setup.py
2. Run the build: python3 setup.py py2app
"""

from setuptools import setup

APP_NAME = 'Stocks Scuola'
APP_SCRIPT = 'run_app.py'
DATA_FILES = [
    'index.html'  # This is crucial! It bundles the HTML file with your app.
]

OPTIONS = {
    'argv_emulation': True,
    'packages': ['webview'],  # Include the pywebview library
    'iconfile': 'icon.icns',  # You can create/add an icon.icns file
    'plist': {
        'CFBundleName': APP_NAME,
        'CFBundleDisplayName': APP_NAME,
        'CFBundleGetInfoString': "Stocks Scuola - Gestore Voti",
        'CFBundleIdentifier': "com.rossolorenzo.stockscuola", # Change this
        'CFBundleVersion': "1.0.0",
        'CFBundleShortVersionString': "1.0",
        'NSHumanReadableCopyright': 'Copyright © 2025, Rosso Lorenzo'
    }
}

setup(
    app=[APP_SCRIPT],
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)