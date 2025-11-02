**File Organizer Tool**

# Summary
The File Organizer Tool is a Python-based program that automatically organizes files in a folder by their type. It scans a directory, categorizes files (Documents, Images, Videos, etc.), moves them into respective folders, and generates a simple summary report.

# Features
-Scans any folder for files
-Automatically creates category folders
-Moves files into correct folders
-Generates summary (file count, size, time)
-Handles errors and logs them safely

# Categories
Category	                Extensions
Documents	        .pdf, .docx, .txt, .xls, .ppt
Images	            .jpg, .png, .gif, .bmp
Videos	            .mp4, .avi, .mkv
Audio	            .mp3, .wav
Archives	        .zip, .rar
Code	            .py, .java, .cpp
Others	            Remaining file types

# Folder Structure

FileOrganizerTool/
│
├── main.py                        # Entry point - runs the program
├── README.md                      # Project documentation
├── requirements.txt               # Dependencies
│
├── organizer/                     # Core package
│   │
│   ├── __init__.py
│   ├── user_input.py              # Handles folder path input + validation
│   ├── file_scanner.py            # Scans directory and retrieves file details
│   ├── category_manager.py        # Defines categories and creates folders only for existing files
│   ├── file_organizer.py          # Moves files with progress bar + error logging
│   ├── statistics_reporter.py     # Generates and displays summary report
│   └── utils.py                   # Utility helpers (logging, formatting, etc.)
│
└── logs/
    └── error_log.txt              # Logs file move errors


# Requirements
Python 3.8 or higher
Libraries: os, shutil, pathlib, datetime
Install via: `pip install -r requirements.txt`

# How to Run
Open terminal in project folder
Run: `python main.py`
Enter the folder path you want to organize
View the summary after organization

## Developed By
Jeetesh Nehete