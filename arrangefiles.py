import os
import shutil
from pathlib import Path

folder = Path(input("Enter the folder path: "))  
file_types ={
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],    
    "Code": [".py", ".java", ".cpp", ".js", ".html", ".css"],
    "Audio": [".mp3", ".wav", ".flac"]
}
def get_category(extension):
    for category, extensions in file_types.items():
        if extension in extensions:
            return category
    return "Others"
if not folder.is_dir():
    print("Invalid folder path.")
    exit()
    
moved = 0

for file in folder.iterdir():
    if not file.is_file():
        continue
    
    category = get_category(file.suffix)
    target_folder = folder/category
    
    target_folder.mkdir(exist_ok=True)
    destination = target_folder/file.name
    
    if destination.exists():
        destination = (
            target_folder/
f"{file.stem}_{moved}{file.suffix}"
        )
        shutil.move(str(file), str(destination))
        print(f"Moved: {file.name} to {destination}")
        moved += 1
    
print(f"\n Total files moved: {moved}")


