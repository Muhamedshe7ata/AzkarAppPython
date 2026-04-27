import tkinter as tk
from tkinter import ttk # Import ttk for themed widgets

class SebhaApp:
    def __init__(self, master):
        self.master = master
        master.title("Digital Sebha")
        master.geometry("250x350") # Increased height to make the reset button visible
        master.resizable(False, False)

        # Apply a modern style
        self.style = ttk.Style()
        self.style.theme_use('clam') # Use 'clam' theme for a flatter look

        # Define custom colors
        self.background_color = "#2E3B4E" # Dark Blue-Grey
        self.counter_color = "#E0E0E0"    # Light Grey
        self.tasbeeh_button_bg = "#4CAF50" # Green
        self.tasbeeh_button_fg = "white"
        self.reset_button_bg = "#F44336"   # Red
        self.reset_button_fg = "white"

        master.configure(bg=self.background_color) # Set background for the main window

        self.counter = 0

        # Counter display
        self.label = tk.Label(master, text=self.counter, font=("Arial", 60, "bold"),
                              bg=self.background_color, fg=self.counter_color)
        self.label.pack(pady=(40, 20)) # More padding top/bottom

        # Tasbeeh button
        self.style.configure('TButton',
                             font=("Arial", 16, "bold"),
                             foreground=self.tasbeeh_button_fg,
                             background=self.tasbeeh_button_bg,
                             borderwidth=0,
                             focusthickness=3,
                             focuscolor='none') # Remove focus border
        self.style.map('TButton',
                       background=[('active', self.darken_color(self.tasbeeh_button_bg, 20))]) # Darken on hover

        self.tasbeeh_button = ttk.Button(master, text="Tasbeeh", command=self.increment_counter, style='TButton')
        self.tasbeeh_button.pack(pady=10, ipadx=20, ipady=10) # Internal padding for a larger button

        # Canvas for circular reset button
        # Ensure sufficient height and padding for the canvas itself
        self.reset_canvas = tk.Canvas(master, width=50, height=50, bg=self.background_color, highlightthickness=0)
        self.reset_canvas.pack(pady=20) # Added padding to separate it further

        # Draw circle and text for reset button
        self.reset_circle = self.reset_canvas.create_oval(5, 5, 45, 45, fill=self.reset_button_bg, outline="")
        self.reset_text = self.reset_canvas.create_text(25, 25, text="R", font=("Arial", 14, "bold"), fill=self.reset_button_fg)

        # Bind click event to the canvas or the circle/text
        self.reset_canvas.bind("<Button-1>", lambda event: self.reset_counter())
        self.reset_canvas.tag_bind(self.reset_circle, "<Button-1>", lambda event: self.reset_counter())
        self.reset_canvas.tag_bind(self.reset_text, "<Button-1>", lambda event: self.reset_counter())

        # Change color on hover for the circular button
        self.reset_canvas.bind("<Enter>", self.on_reset_hover_enter)
        self.reset_canvas.bind("<Leave>", self.on_reset_hover_leave)
        self.reset_canvas.tag_bind(self.reset_circle, "<Enter>", self.on_reset_hover_enter)
        self.reset_canvas.tag_bind(self.reset_circle, "<Leave>", self.on_reset_hover_leave)
        self.reset_canvas.tag_bind(self.reset_text, "<Enter>", self.on_reset_hover_enter)
        self.reset_canvas.tag_bind(self.reset_text, "<Leave>", self.on_reset_hover_leave)


    def increment_counter(self):
        self.counter += 1
        self.label.config(text=self.counter)

    def reset_counter(self):
        self.counter = 0
        self.label.config(text=self.counter)

    def darken_color(self, hex_color, amount):
        """Darkens a hex color by a given amount."""
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        darker_rgb = tuple(max(0, c - amount) for c in rgb)
        return '#%02x%02x%02x' % darker_rgb

    def on_reset_hover_enter(self, event):
        hover_color = self.darken_color(self.reset_button_bg, 20)
        self.reset_canvas.itemconfig(self.reset_circle, fill=hover_color)

    def on_reset_hover_leave(self, event):
        self.reset_canvas.itemconfig(self.reset_circle, fill=self.reset_button_bg)


# Create the main window
root = tk.Tk()
app = SebhaApp(root)
root.mainloop()
