from importlib.machinery import EXTENSION_SUFFIXES
import os
import shutil
import tkinter as tk
from tkinter import filedialog

# Extension to folder map
extensions = {
    'pdf': 'PDFs',
    'png': 'Photos',
    'jpg': 'Photos',
    'jpeg': 'Photos',
    'doc': 'Documents',
    'docx': 'Documents',
    'txt': 'Documents',
    'pptx': 'Documents',
    'alp': 'Software',
    'csv': 'Data',
    'xlsx': 'Data',
    'zip': 'Archive',
    'rar': 'Archive',
    'exe': 'Applications',
    'mp3': 'Music',
    'wav': 'Music',
    'mp4': 'Videos',
    'avi': 'Videos',
    'flv': 'Videos',
    'wmv': 'Videos'
}

def choose_folder_path():
    root = tk.Tk()
    root.withdraw()
    folder_path = filedialog.askdirectory()
    return folder_path if folder_path else None

def folderchoice1():
    print("Where are we grabbing our files?")
    return choose_folder_path()

def folderchoice2():
    print("Where are we putting our files?")
    return choose_folder_path()

source = folderchoice1()
destination = folderchoice2()

if source and destination:
    sourcefiles = os.listdir(source)
    for item in sourcefiles:
        file_path = os.path.join(source, item)
        if os.path.isfile(file_path):
            ext = os.path.splitext(item)[1][1:].lower()
            # Move .lnk files (shortcuts) to a "Shortcuts" folder in the source directory
            if ext == "lnk":
                shortcut_folder = os.path.join(source, "Shortcuts")
                os.makedirs(shortcut_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(shortcut_folder, item))
                print(f"Moved shortcut {item} to {shortcut_folder}")
                continue  # Skip further processing for shortcuts
            folder_name = extensions.get(ext)
            if folder_name:
                dest_folder = os.path.join(destination, folder_name)
            else:
                dest_folder = os.path.join(destination, "Misc")
            os.makedirs(dest_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(dest_folder, item))
            print(f"Moved {item} to {dest_folder}")
else:
    print("Source or destination folder not selected.")