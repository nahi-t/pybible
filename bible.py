import tkinter as tk
from tkinter import ttk
import json

# Load full Amharic Bible JSON
with open("./amharic-bible-json/amharic_bible.json", "r", encoding="utf-8") as f:
    bible = json.load(f)

# Extract books
books = bible["books"]

# GUI setup
root = tk.Tk()
root.title("Amharic Bible")
root.geometry("800x600")

# Variables
book_var = tk.StringVar()
chapter_var = tk.StringVar()

# UI Elements
book_label = ttk.Label(root, text="መጽሐፍ ይምረጡ:")
book_label.pack(pady=5)

book_combo = ttk.Combobox(root, textvariable=book_var, width=50, state="readonly")
book_combo["values"] = [book["title"] for book in books]
book_combo.pack()

chapter_label = ttk.Label(root, text="ምዕራፍ ይምረጡ:")
chapter_label.pack(pady=5)

chapter_combo = ttk.Combobox(root, textvariable=chapter_var, width=20, state="readonly")
chapter_combo.pack()

# Text box to display verses
text_box = tk.Text(root, wrap=tk.WORD, font=("Noto Sans Ethiopic", 14))
text_box.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

# Update chapters when a book is selected
def update_chapters(event=None):
    selected_book = book_var.get()
    for book in books:
        if book["title"] == selected_book:
            chapter_combo["values"] = [ch["chapter"] for ch in book["chapters"]]
            chapter_var.set('')
            text_box.delete("1.0", tk.END)
            break

# Show verses when a chapter is selected
def show_verses(event=None):
    selected_book = book_var.get()
    selected_chapter = chapter_var.get()
    text_box.delete("1.0", tk.END)

    for book in books:
        if book["title"] == selected_book:
            for chapter in book["chapters"]:
                if chapter["chapter"] == selected_chapter:
                    for i, verse in enumerate(chapter["verses"], 1):
                        text_box.insert(tk.END, f"{i}. {verse}\n\n")
                    return

# Bind actions
book_combo.bind("<<ComboboxSelected>>", update_chapters)
chapter_combo.bind("<<ComboboxSelected>>", show_verses)

# Start GUI loop
root.mainloop()
