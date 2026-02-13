# Installation Script for Python

# This script installs Python on your machine.

import os
import platform
import subprocess

def show_completion_message():
    """Display completion message based on the operating system"""
    os_type = platform.system()
    
    if os_type == "Windows":
        # For Windows, use the built-in notification system
        title = "Installation Complete"
        message = "Python installation has been completed successfully!"
        os.system(f'powershell -Command "[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications.ToastNotificationManager, ContentType = WindowsRuntime] | Out-Null; [Windows.UI.Notifications.ToastNotification, Windows.UI.Notifications.ToastNotification, ContentType = WindowsRuntime] | Out-Null; [Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null; $APP_ID = \'Python.Installer\'; $template = @"<toast><visual><binding template=\'ToastText02\'><text id=\'1\'>{title}</text><text id=\'2\'>{message}</text></binding></visual></toast>"@; $xml = New-Object Windows.Data.Xml.Dom.XmlDocument; $xml.LoadXml($template); $toast = New-Object Windows.UI.Notifications.ToastNotification $xml; [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($APP_ID).Show($toast)"')
        
    elif os_type == "Darwin":  # macOS
        # For macOS, use osascript
        message = "Python installation has been completed successfully!"
        os.system(f'osascript -e \\"display notification "{message}" with title "Installation Complete"\\"')
        
    elif os_type == "Linux":
        # For Linux, use notify-send
        message = "Python installation has been completed successfully!"
        os.system(f'notify-send "Installation Complete" "{message}"')
    else:
        print("Installation completed successfully!")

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
    show_completion_message()