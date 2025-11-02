import datetime
from organizer.user_input import get_folder_path
from organizer.file_scanner import scan_files
from organizer.category_manager import create_category_folders
from organizer.file_organizer import organize_files
from organizer.statistics_reporter import generate_report

def main():
    print("========================================")
    print("       FILE ORGANIZER TOOL v1.0         ")
    print("========================================\n")

    folder_path = get_folder_path()
    start_time = datetime.datetime.now()

    print("\n[INFO] Scanning directory...")
    files = scan_files(folder_path)
    print(f"[INFO] Found {len(files)} files.\n")

    create_category_folders(folder_path, files)
    results = organize_files(files, folder_path)

    generate_report(results, start_time)

if __name__ == "__main__":
    main()
