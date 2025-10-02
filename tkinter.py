import tkinter as tk

root = tk.Tk()
root.title("My First Tkinter App")

label = tk.Label(root, text="Hello, Tkinter!", font=("Arial", 14))
label.pack(pady=20)

button = tk.Button(root, text="Close", command=root.destroy)
button.pack(pady=10)

root.mainloop()
