import os

def get_folder_path():
    while True:
        folder_path = input("Enter the folder path to organize: ").strip('"')
        if os.path.isdir(folder_path):
            return folder_path
        else:
            print("[ERROR] Invalid path. Please enter a valid directory.\n")
