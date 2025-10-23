import tkinter as tk
from tkinter import ttk, messagebox  

class CustomEntryBox(tk.Frame):
    """A custom widget combining an Entry box and a Button with dynamic styling."""
    def __init__(self, master=None, placeholder="Enter text...", **kwargs):
        super().__init__(master, **kwargs)

        self.placeholder = placeholder
        self.configure(bg="#f4f4f4")

        # ==========================
        # Entry Widget
        # ==========================
        self.entry = ttk.Entry(self, width=30)
        self.entry.grid(row=0, column=0, padx=(5, 0), pady=5, ipady=3)
        self.entry.insert(0, self.placeholder)
        self.entry.config(foreground="gray")
        self.entry.bind("<FocusIn>", self._on_focus_in)
        self.entry.bind("<FocusOut>", self._on_focus_out)
        self.entry.bind("<KeyRelease>", self._on_key_release)

        # ==========================
        # Button Widget
        # ==========================
        self.button = ttk.Button(self, text="Submit", command=self._on_submit, state="disabled")
        self.button.grid(row=0, column=1, padx=5, pady=5)

    # ==========================
    # Event Handlers
    # ==========================
    def _on_focus_in(self, event):
        """Clear placeholder when entry is focused."""
        if self.entry.get() == self.placeholder:
            self.entry.delete(0, tk.END)
            self.entry.config(foreground="black")

    def _on_focus_out(self, event):
        """Restore placeholder if entry is empty."""
        if not self.entry.get().strip():
            self.entry.insert(0, self.placeholder)
            self.entry.config(foreground="gray")
            self.button.config(state="disabled")

    def _on_key_release(self, event):
        """Handle real-time validation of input."""
        text = self.entry.get().strip()
        if text and text != self.placeholder:
            self.button.config(state="normal")
            self.entry.config(foreground="black")
        else:
            self.button.config(state="disabled")

    def _on_submit(self):
        """Action when the button is clicked."""
        text = self.entry.get().strip()
        if text and text != self.placeholder:
            print(f"Submitted: {text}")
            messagebox.showinfo("Submitted", f"You entered: {text}")   # ✅ Fixed usage
            self.entry.delete(0, tk.END)
            self.button.config(state="disabled")

# ==========================
# Main Application
# ==========================
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Custom Entry Box with Dynamic Styling")
    root.geometry("400x150")
    root.resizable(False, False)
    root.configure(bg="#f4f4f4")

    tk.Label(
        root,
        text="Dynamic Entry Box Example",
        font=("Segoe UI", 14, "bold"),
        bg="#f4f4f4"
    ).pack(pady=10)

    # Create and pack custom entry widget
    custom_entry = CustomEntryBox(root)
    custom_entry.pack(pady=10)

    root.mainloop()
