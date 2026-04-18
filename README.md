![License](https://img.shields.io/badge/License-MIT-red)

# 📁 File Organizer Tool v1.0

A powerful and intelligent Python-based File Organizer Tool that automatically sorts files into categorized folders, improving directory structure and file accessibility.

---

## 🚀 Features

* 📂 Accepts folder path via CLI
* 🔍 Scans all files in the directory
* 🧠 Categorizes files by extension
* 📁 Creates folders only when required (no empty folders)
* 🔄 Moves files safely without overwriting
* ⚠️ Handles duplicate filenames automatically
* 📊 Displays real-time progress bar
* 📈 Generates detailed summary report
* 📝 Logs errors in `logs/error_log.txt`

---

## 🧠 How It Works

1. User inputs the folder path
2. Tool scans all files in the directory
3. Files are categorized into predefined groups
4. Required folders are created dynamically
5. Files are moved into their respective folders
6. A final report is displayed

---

## 📊 Sample Output

```
[INFO] Scanning directory...
[INFO] Found 12 files.

[INFO] Organizing files...
Progress |████████████████████████████| 100%

========================================
           ORGANIZATION REPORT
========================================
Total Files Processed : 12
Files Moved           : 10
Files Skipped         : 1
Errors Encountered    : 1
Total Size Organized  : 1.24 GB
Execution Time        : 2.31 seconds
========================================

File organization completed successfully!
```

---

## 🖥️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Jason4925/File-Organizer-Tool.git
cd FileOrganizerTool
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Application

```bash
python main.py
```

---

## 📂 Project Structure

```
FileOrganizerTool/
│
├── main.py
├── README.md
├── requirements.txt
│
├── organizer/
│   ├── user_input.py
│   ├── file_scanner.py
│   ├── category_manager.py
│   ├── file_organizer.py
│   ├── statistics_reporter.py
│   ├── utils.py
│
└── logs/
    └── error_log.txt
```

---

## 🧩 Categories Supported

* 📄 Documents
* 🖼️ Images
* 🎬 Videos
* 🎵 Audio
* 📦 Archives
* 💻 Code
* ⚙️ Executables
* 📁 Others

---

## ⚙️ Tech Stack

* **Python 3.8+**
* Standard Libraries (os, shutil, datetime, etc.)
* tqdm (progress bar)
* colorama (console formatting)
* humanize (readable output)

---

## ⚠️ Limitations

* CLI-based (No GUI yet)
* No undo functionality
* Does not organize subfolders recursively (can be added)

---

## 🛠️ Future Enhancements

* GUI version (Tkinter / PyQt)
* Recursive folder organization
* Undo feature
* Scheduled auto-organization
* Web dashboard

---

## 📄 Technical Documentation 
You can read the full technical documentation here: 
[📄 View Technical Document](File_Organizer_Tool.pdf)

## 📜 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute.

---

## 👨‍💻 Author

**Jeetesh Nehete**

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
