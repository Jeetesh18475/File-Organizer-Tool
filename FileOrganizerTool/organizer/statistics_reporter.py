import datetime

def format_size(size_bytes):
    """Formats size in human-readable units."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024 ** 3:
        return f"{size_bytes / (1024 ** 2):.2f} MB"
    else:
        return f"{size_bytes / (1024 ** 3):.2f} GB"

def generate_report(stats, start_time):
    """Displays the summary report."""
    end_time = datetime.datetime.now()
    duration = (end_time - start_time).total_seconds()

    print("\n========================================")
    print("           ORGANIZATION REPORT          ")
    print("========================================")
    print(f"Total Files Processed : {stats['total_files']}")
    print(f"Files Moved           : {stats['moved']}")
    print(f"Files Skipped         : {stats['skipped']}")
    print(f"Errors Encountered    : {stats['errors']}")
    print(f"Total Size Organized  : {format_size(stats['total_size'])}")
    print(f"Execution Time        : {duration:.2f} seconds")
    print("========================================")
    print("File organization completed successfully!\n")
