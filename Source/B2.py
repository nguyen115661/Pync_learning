import tkinter as tk

root = tk.Tk()
root.title("Ví dụ Radiobutton")

# Biến dùng chung cho 2 nút chọn chiều đổi
chieu_doi = tk.StringVar(value="C_to_F")

rb1 = tk.Radiobutton(root, text="°C → °F", variable=chieu_doi, value="C_to_F")
rb2 = tk.Radiobutton(root, text="°F → °C", variable=chieu_doi, value="F_to_C")
rb1.pack(anchor="w", padx=20)
rb2.pack(anchor="w", padx=20)

lbl = tk.Label(root, text="Đang chọn: C_to_F")
lbl.pack(pady=10)

def xem_lua_chon():
    lbl.config(text=f"Đang chọn: {chieu_doi.get()}")

tk.Button(root, text="Kiểm tra", command=xem_lua_chon).pack(pady=5)

root.mainloop()