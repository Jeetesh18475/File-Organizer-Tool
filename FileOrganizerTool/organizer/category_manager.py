# import os

# CATEGORIES = {
#     "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx"],
#     "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".ico", ".webp"],
#     "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
#     "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
#     "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
#     "Code": [".py", ".java", ".cpp", ".c", ".js", ".html", ".css", ".php", ".sql", ".json", ".xml"],
#     "Executables": [".exe", ".msi", ".apk", ".deb", ".dmg"],
# }

# def get_file_category(filename):
#     """Returns the category name based on file extension."""
#     ext = os.path.splitext(filename)[1].lower()
#     for category, extensions in CATEGORIES.items():
#         if ext in extensions:
#             return category
#     return "Others"

# def create_category_folders(base_path):
#     """Creates all category folders in the target directory."""
#     for category in list(CATEGORIES.keys()) + ["Others"]:
#         folder_path = os.path.join(base_path, category)
#         if not os.path.exists(folder_path):
#             os.makedirs(folder_path)




import os

# ============================================================
# STANDARD FILE CATEGORIES (as per project summary)
# ============================================================
CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".ico", ".webp"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Code": [".py", ".java", ".cpp", ".c", ".js", ".html", ".css", ".php", ".sql", ".json", ".xml"],
    "Executables": [".exe", ".msi", ".apk", ".deb", ".dmg"]
}

# ============================================================
# FUNCTION: Determine the file category based on extension
# ============================================================
def get_file_category(filename):
    """
    Return the category for the given file based on its extension.
    If no match or no extension, classify as 'Others'.
    """
    ext = os.path.splitext(filename)[1].lower().strip()
    if not ext:
        return "Others"
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


# ============================================================
# FUNCTION: Create category folders (only those required)
# ============================================================
def create_category_folders(base_path, files):
    """
    Create folders only for categories that exist among files.
    Always create 'Others' folder if any file falls there or no files matched.
    """
    created = set()
    has_others = False

    # Check all files to decide which folders to create
    for file in files:
        category = get_file_category(file)
        if category == "Others":
            has_others = True
        if category != "Others" and category not in created:
            os.makedirs(os.path.join(base_path, category), exist_ok=True)
            created.add(category)

    # Always ensure 'Others' folder exists
    if has_others or not created:
        os.makedirs(os.path.join(base_path, "Others"), exist_ok=True)
        created.add("Others")

    # Optional: Return which folders were made (for summary/logging)
    return list(created)

