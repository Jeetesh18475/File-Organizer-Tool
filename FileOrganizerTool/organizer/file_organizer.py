import os
import shutil
import time
from .category_manager import get_file_category
from .utils import print_progress_bar, log_action

def organize_files(files, base_path):
    """Moves files into categorized folders."""
    total = len(files)
    moved = 0
    skipped = 0
    errors = 0
    total_size = 0

    print("[INFO] Organizing files...\n")

    for i, file_path in enumerate(files, start=1):
        try:
            filename = os.path.basename(file_path)
            category = get_file_category(filename)
            dest_folder = os.path.join(base_path, category)
            os.makedirs(dest_folder, exist_ok=True)
            dest_path = os.path.join(dest_folder, filename)

            # Skip if already in correct folder
            if os.path.abspath(file_path) == os.path.abspath(dest_path):
                skipped += 1
            else:
                # Handle duplicates safely
                if os.path.exists(dest_path):
                    name, ext = os.path.splitext(filename)
                    new_name = f"{name}_{int(time.time())}{ext}"
                    dest_path = os.path.join(dest_folder, new_name)

                shutil.move(file_path, dest_path)
                moved += 1
                total_size += os.path.getsize(dest_path)

        except Exception as e:
            errors += 1
            log_action(f"Error moving {file_path}: {e}")

        print_progress_bar(i, total, prefix="Progress", suffix="Complete")

    return {
        "total_files": total,
        "moved": moved,
        "skipped": skipped,
        "errors": errors,
        "total_size": total_size,
    }

