import tkinter as tk




root = tk.Tk()
root.title("Chuyen doi nhet do")

#bien dung chung cho 2 nut doi chieu
chieu_doi = tk.StringVar(value="C_to_F")


rb1 = tk.Radiobutton(root, text = "°C → °F", variable=chieu_doi, value="C_to_F")
rb2 = tk.Radiobutton(root, text="°F → °C", variable="F_to_C")

#anchor la de neo no ve huong nao do
rb1.pack(anchor="w", padx = 20)
rb2.pack(anchor="w", padx = 20)
#label Dang chon : c_to_f
lbl = tk.Label (root, text = "Dang chon: C_to_F")
lbl.pack(pady = 10)

def view_opt():
    #dung de cap nhat hoac thay doi thuoc tinh cua lbl sau khi no duoc tao
    #.get de lay chieu doi hien tai
    #text = f"" de 
    lbl.config(text = f"Dang chon: {chieu_doi.get()}")
root.mainloop()