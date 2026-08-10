from pathlib import Path

file_types = {
    ".jpg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".docx": "Documents",
    ".mp3": "Music",
    ".wav": "Music",
    ".mp4": "Videos",
}

folder = Path("Downloads")


def main():

    for file in folder.iterdir():
        if file.is_file():
            folder_name = file_types.get(file.suffix.lower())
            print(file.name, "->", folder_name)

    
            if folder_name:
                destination_folder = folder / folder_name
                destination_folder.mkdir(exist_ok=True)
                destination_file = destination_folder / file.name
                if destination_file.exists():
                    counter = 1

                    while destination_file.exists():
                        new_name = f"{file.stem}_{counter}{file.suffix}"
                        destination_file = destination_folder / new_name
                        counter += 1
                file.rename(destination_file)

if __name__ == "__main__":
    main()