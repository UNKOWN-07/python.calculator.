import tkinter as tk

def click(event):
    current = entry.get()  # Get current text from input
    text = event.widget.cget("text")  # Get text of clicked button

    if text == "=":
        try:
            result = eval(current)  # Evaluate the math expression
            entry.delete(0, tk.END)  # Clear the entry box
            entry.insert(tk.END, result)  # Show result
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif text == "C":
        entry.delete(0, tk.END)  # Clear button
    else:
        entry.insert(tk.END, text)  # Add number/operator to input

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

# Entry box to show input and result
entry = tk.Entry(root, font="Arial 20", borderwidth=5, relief="ridge")
entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)

# Buttons
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for btn_text in row:
        btn = tk.Button(frame, text=btn_text, font="Arial 18", relief="groove", border=2)
        btn.pack(side="left", expand=True, fill="both", padx=2, pady=2)
        btn.bind("<Button-1>", click)  # Connect button click to function

root.mainloop()  # Run the app