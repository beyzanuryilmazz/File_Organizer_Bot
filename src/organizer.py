class FileOrganizer:
    #We put the file path into self with the __init__ function so that it can be stored
    # from the moment the object is created.
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def organize(self):
        for item in self.folder_path.iterdir():
            if item.is_file():
                print(item.name)

