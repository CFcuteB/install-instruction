# Installation Script for Python

# This script installs Python on your machine.

import os
import platform

def install_python():
    os_type = platform.system()
    if os_type == "Windows":
        os.system("winget install Python.Python3")
    elif os_type == "Linux":
        os.system("sudo apt-get install python3")
    elif os_type == "Darwin":  # macOS
        os.system("brew install python")
    else:
        print("Unsupported OS")

if __name__ == '__main__':
    install_python()