import tkinter as tk
from tkinter import ttk
from googletrans import Translator

def translate_text():
    translator = Translator()
    translated_text = translator.translate(text_entry.get(), dest=destination_language.get())
    translated_label.config(text=translated_text.text)

# Create the main window
root = tk.Tk()
root.title("Language Translator")

# Input text
tk.Label(root, text="Enter text:").pack()
text_entry = tk.Entry(root, width=50)
text_entry.pack()

# Destination language selection
tk.Label(root, text="Select destination language:").pack()
destination_language = ttk.Combobox(root, values=["en", "es", "fr", "de", "it", "ja", "ko", "zh-CN", "zh-TW"])
destination_language.pack()

# Translate button WITHOUT command
translate_button = tk.Button(root, text="Translate")
translate_button.pack()

# Display translated text
translated_label = tk.Label(root, text="")
translated_label.pack()

# Start the GUI
root.mainloop()
