import tkinter as tk


root = tk.Tk()
#dat ten cua so
root.title("hihi meomeooo")
root.geometry("500x500")   #khoi tao san 

frame = tk.Frame(root, bg = "#ffffff")
frame.pack (fill = "both", expand=True, padx=10, pady=10)

root.mainloop()