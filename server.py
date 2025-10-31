import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from datetime import datetime
import json
import os
class App:
    def __init__(self , root):
        self.root = root
        self.root.title('PythonServer')
        self.root.geometry('800x600')

def main():
    root = tk.Tk()
    app = App(root)
    root.mainloop()
if __name__ == '__main__':
    main()
