import tkinter as tk

root = tk.Tk()
root.title("Ví dụ Label")

lbl_huong_dan = tk.Label(root, text="Chào mừng đến với Tkinter!")
lbl_huong_dan.pack(pady=10)

lbl_kq = tk.Label(root, text="Kết quả: chưa tính", fg="blue", font=("Arial", 12, "bold"))
lbl_kq.pack(pady=10)

# Cách thay đổi nội dung Label sau khi đã tạo: dùng .config(text=...)
lbl_kq.config(text="Kết quả: BMI = 22.5 (Bình thường)")

root.mainloop()