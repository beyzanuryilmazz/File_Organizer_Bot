from pathlib import Path
# We import the Robot class
from src.organizer import FileOrganizer

# We fixed the variable name as TEST_DIR
TEST_DIR = Path("test_folder")

def main():
    print("--- File Editor ---")

    # 1. Security Check
    if not TEST_DIR.exists():
        print(f"ERROR: '{TEST_DIR}' no folder!")
        return

    print(f"Destination folder found: {TEST_DIR.absolute()}")

    # 2. Calling the Robot
    # TEST_DIR here is the "test_folder" path we defined above.
    app = FileOrganizer(TEST_DIR)
    app.organize()

if __name__ == "__main__":
    main()