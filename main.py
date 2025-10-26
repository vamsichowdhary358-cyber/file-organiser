import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox

# -------------------------------
# 🗂️ GUI File Organizer Tool
# -------------------------------

def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        messagebox.showerror("Error", "❌ The folder path does not exist.")
        return

    # Define file categories
    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
        "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xls", ".xlsx"],
        "Videos": [".mp4", ".mkv", ".mov", ".avi"],
        "Music": [".mp3", ".wav", ".m4a"],
        "Archives": [".zip", ".rar", ".tar", ".gz"],
        "Code": [".py", ".java", ".c", ".cpp", ".js", ".html", ".css"],
        "Others": []  # Unmatched files go here
    }

    moved_files = []

    # Loop through all files in the folder
    for file in folder.iterdir():
        if file.is_file():
            moved = False
            for category, extensions in file_types.items():
                if file.suffix.lower() in extensions:
                    category_folder = folder / category
                    category_folder.mkdir(exist_ok=True)
                    shutil.move(str(file), str(category_folder / file.name))
                    moved_files.append(f"{file.name} → {category}/")
                    moved = True
                    break

            if not moved:  # For files not matching any category
                other_folder = folder / "Others"
                other_folder.mkdir(exist_ok=True)
                shutil.move(str(file), str(other_folder / file.name))
                moved_files.append(f"{file.name} → Others/")

    # Show summary
    if moved_files:
        messagebox.showinfo("Success", "🎉 Folder organized successfully!\n\n" + "\n".join(moved_files))
    else:
        messagebox.showinfo("Info", "No files found to organize!")

# -------------------------------
# GUI Layout
# -------------------------------

def browse_folder():
    folder_selected = filedialog.askdirectory()
    folder_path_var.set(folder_selected)

def start_organizing():
    folder = folder_path_var.get()
    if folder:
        organize_folder(folder)
    else:
        messagebox.showwarning("Warning", "Please select a folder first!")

# -------------------------------
# Main Tkinter Window
# -------------------------------

root = tk.Tk()
root.title("Python File Organizer")
root.geometry("1000x500")
root.resizable(False, False)

# Folder selectiongit config --list

folder_path_var = tk.StringVar()

tk.Label(root, text="Select Folder to Organize:", font=("Arial", 12)).pack(pady=20)
tk.Entry(root, textvariable=folder_path_var, width=50).pack(pady=5)
tk.Button(root, text="Browse", command=browse_folder, width=15, bg="#4CAF50", fg="white").pack(pady=5)
tk.Button(root, text="Organize Files", command=start_organizing, width=20, bg="#2196F3", fg="white").pack(pady=15)

# Run the GUI
root.mainloop()
