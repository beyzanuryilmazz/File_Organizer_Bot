import shutil
from src.constants import FILE_EXTENSIONS


class FileOrganizer:
    #We put the file path into self with the __init__ function so that it can be stored
    # from the moment the object is created.
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def organize(self):
        for item in self.folder_path.iterdir():
            if item.is_file():
                file_suffix = item.suffix.lower()
                if file_suffix in FILE_EXTENSIONS:
                    # You took the name from the dictionary
                    folder_name = FILE_EXTENSIONS[file_suffix]
                    # Address merged.
                    # The / symbol here is used to concatenate paths in the pathlib library.
                    target_folder = self.folder_path / folder_name
                    target_folder.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(item), str(target_folder))
                    print(f"Moved {item.name} to {target_folder}")
                else:
                    print(f"Unknown File Extension: {item.name}")
            else:
                continue


