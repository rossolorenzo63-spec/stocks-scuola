import webview
import os

"""
This script runs the web app in a development window.
It's the fastest way to test your application.
"""

# Path to the HTML file (assumes it's in the same directory)
html_file = os.path.join(os.path.dirname(__file__), 'index.html')

if __name__ == '__main__':
    # Create a native window
    window = webview.create_window(
        'Stocks Scuola',  # Window title
        html_file,       # URL or file path to load
        width=450,         # Set a good starting width
        height=750,        # Set a good starting height
        resizable=True,   # Allow resizing
        min_size=(400, 600) # Set a minimum size
    )
    
    # Start the webview event loop
    webview.start()