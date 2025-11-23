# File Organizer Bot

**File Organizer Bot** is a lightweight, Python-based automation tool designed to declutter your directories instantly. It scans a target folder and automatically sorts files into organized subfolders (like Images, Documents, Music) based on their file extensions.

## Features

- **Smart Scanning:** Iterates through the target directory efficiently using `pathlib`.
- **Automatic Categorization:** Sorts files into specific folders based on extensions (e.g., `.jpg` → `Pictures`).
- **Safe Handling:** Automatically creates missing directories and handles file paths safely.
- **Error Handling:** Skips unknown file extensions without crashing.
- **Real-Time Feedback:** Provides detailed console logs for every moved file.
- **Zero Dependencies:** Built entirely with Python's standard library. No `pip install` required!

## Tech Stack

- **Python 3.13**
- **pathlib:** For modern, object-oriented file system paths.
- **shutil:** For high-level file operations (moving files).

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/beyzanuryilmazz/File_Organizer_Bot.git](https://github.com/beyzanuryilmazz/File_Organizer_Bot.git)

2. **Run the bot:**
    ```bash
   python main.py
   
## Configuration
- **You can easily customize which file extensions go into which folder by editing the src/constants.py file:**
    ```bash
  FILE_EXTENSIONS = {
    ".jpg": "Pictures",
    ".png": "Pictures",
    ".pdf": "Documents",
    ".mp4": "Videos",
    # Add your own rules here:
    ".py": "Python_Scripts"}

## License

- **This project is open-source and available for educational purposes.**
