import os

def scan_files(folder_path):
    """Scans all files in the given directory (non-recursive)."""
    files = []
    for entry in os.scandir(folder_path):
        if entry.is_file():
            files.append(entry.path)
    return files
