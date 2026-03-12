import os
import shutil

# 🟦 CHANGE THIS to the folder you want to organize
FOLDER = r"C:\Users\denni\Downloads"

# File type categories
FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi"],
}

def organize_files():
    for filename in os.listdir(FOLDER):
        filepath = os.path.join(FOLDER, filename)

        # Skip folders
        if os.path.isdir(filepath):
            continue

        # Get file extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Find category
        dest_folder = None
        for category, extensions in FILE_TYPES.items():
            if ext in extensions:
                dest_folder = category
                break

        if dest_folder is None:
            dest_folder = "Other"

        # Create folder if missing
        target_path = os.path.join(FOLDER, dest_folder)
        os.makedirs(target_path, exist_ok=True)

        # Move file
        shutil.move(filepath, os.path.join(target_path, filename))
        print(f"Moved: {filename} -> {dest_folder}")

    print("\n✅ Done! Files organized successfully.")

organize_files()
