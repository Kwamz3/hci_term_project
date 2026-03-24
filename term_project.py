import tkinter as tk
from tkinter import messagebox

class SimpleTaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("HCI Task Manager")
        self.root.geometry("1440x1280")
        
        # State Management
        self.is_dark_mode = False
        self.tasks = []

        # UI Colors
        self.colors = {
            "bg": "#f0f0f0", "fg": "#000000", "entry": "#ffffff", "btn": "#e0e0e0"
        }
        self.dark_colors = {
            "bg": "#2d2d2d", "fg": "#ffffff", "entry": "#3d3d3d", "btn": "#4a4a4a"
        }

        # Main Layout Container
        self.main_frame = tk.Frame(self.root, bg=self.colors["bg"], padx=20, pady=20)
        self.main_frame.pack(expand=True, fill="both")

        # 1. Header & Toggle
        self.header = tk.Label(self.main_frame, text="My Tasks", font=("Arial", 16, "bold"), 
                              bg=self.colors["bg"], fg=self.colors["fg"])
        self.header.pack(pady=(0, 10))

        self.toggle_btn = tk.Button(self.main_frame, text="Toggle Dark Mode", 
                                   command=self.toggle_theme, bg=self.colors["btn"])
        self.toggle_btn.pack(pady=(0, 20))

        # 2. Input Area (Error Prevention: Label and Entry)
        self.input_label = tk.Label(self.main_frame, text="Enter new task:", 
                                   bg=self.colors["bg"], fg=self.colors["fg"])
        self.input_label.pack(anchor="w")
        
        self.task_entry = tk.Entry(self.main_frame, font=("Arial", 12), bg=self.colors["entry"])
        self.task_entry.pack(fill="x", pady=5)

        self.add_btn = tk.Button(self.main_frame, text="Add Task", command=self.add_task,
                                bg="#4caf50", fg="white", font=("Arial", 10, "bold"))
        self.add_btn.pack(fill="x", pady=(0, 20))

        # 3. List Display Area
        self.listbox = tk.Listbox(self.main_frame, font=("Arial", 12), bg=self.colors["entry"], 
                                 fg=self.colors["fg"], selectbackground="#2196f3")
        self.listbox.pack(fill="both", expand=True, pady=5)

        # 4. Action Area
        self.delete_btn = tk.Button(self.main_frame, text="Delete Selected Task", 
                                   command=self.delete_task, bg="#f44336", fg="white")
        self.delete_btn.pack(fill="x", pady=10)

        # Status Bar (Visibility of System Status)
        self.status_var = tk.StringVar(value="Ready")
        self.status_bar = tk.Label(self.main_frame, textvariable=self.status_var, 
                                  bd=1, relief="sunken", anchor="w", bg=self.colors["bg"], fg=self.colors["fg"])
        self.status_bar.pack(side="bottom", fill="x")

    def add_task(self):
        task = self.task_entry.get().strip()
        if task: # Error Prevention: Prevent empty inputs
            self.listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
            self.status_var.set(f"Added: {task}") # System Status
        else:
            messagebox.showwarning("Input Error", "Please enter a task before adding.")

    def delete_task(self):
        try:
            selected_idx = self.listbox.curselection()[0]
            task_name = self.listbox.get(selected_idx)
            self.listbox.delete(selected_idx)
            self.status_var.set(f"Deleted: {task_name}") # System Status
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        theme = self.dark_colors if self.is_dark_mode else self.colors
        
        # Apply theme updates
        self.root.configure(bg=theme["bg"])
        self.main_frame.configure(bg=theme["bg"])
        self.header.configure(bg=theme["bg"], fg=theme["fg"])
        self.input_label.configure(bg=theme["bg"], fg=theme["fg"])
        self.task_entry.configure(bg=theme["entry"], fg=theme["fg"], insertbackground=theme["fg"])
        self.listbox.configure(bg=theme["entry"], fg=theme["fg"])
        self.status_bar.configure(bg=theme["bg"], fg=theme["fg"])
        self.status_var.set("Theme switched")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleTaskApp(root)
    root.mainloop()