import tkinter as tk

from tkinter import messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
#lu lai thong tin sau khi an tinh bmi
ds_ten = []
ds_bmi = []
#Ham ktra nhap lieu

def xep_loai(bmi):
    if bmi < 18.5:
        return 'Gay'
    elif 18.5 <= bmi <25:
        return 'Binh thuong'
    elif 25 <= bmi < 30:
        return 'Thua can'
    elif bmi > 30:
        return 'Beo phi'
    
def ve_bieu_do():
    ax.clear()
    if ds_bmi:
        vi_tri = list(range(len(ds_bmi)))
        mau = ['C' + str (i % 10) for i in vi_tri]
        cot = ax.bar(vi_tri, ds_bmi, color=mau)
        ax.set_xticks(vi_tri)
        ax.set_xticklabels(ds_ten)
        ax.bar_label(cot, fmt = '%.1f')
    ax.margins(y=0.1)
    ax.set_title('Chi so BMI da tinh')
    ax.set_ylabel('BMI')
    canvas.draw()

def tinh_bmi():
    ten = o_ten.get().strip()
    if ten == "":
        messagebox.showerror('Loi', 'Ho ten khong duoc de trong')
        return
    if ten.isdigit():
        messagebox.showerror('Loi', 'Ho ten khong duoc co so')
        return

    try:
        can = float(o_can.get().replace(',','.'))
    except ValueError:
        messagebox.showerror('Loi', 'Can nang phai la mot so')
        return
    if not (0 <= can <= 300):
        messagebox.showerror('Loi', 'Can nang phai la tu 0->300 kg', 'Ban beo qua')
        return
    try:
        cao = float(o_cao.get().replace(',', '.'))  #Thay 1,7 -> 1.7
    except ValueError:
        messagebox.showerror('loi', 'chieu cao phai la 1 so')
        return
    if not (0 <= cao <= 3):
        messagebox.showerror('Loi', 'Chieu cao phai la tu 0->3 m', 'ban qua cao')
        return
    
    bmi = round(can / (cao*cao), 1)
    loai = xep_loai(bmi)
    nhan_kq.config(text=f'BMI = {bmi:.1f} ({loai})')
    
    ds_ten.append(ten)
    ds_bmi.append(bmi)
    ve_bieu_do()
    #xoa sau khi nhap xong
    o_ten.delete(0, 'end')
    o_can.delete(0, 'end')
    o_cao.delete(0, 'end')

root = tk.Tk()
root.geometry("1920x1080")
root.title("May tinh chi so BMI")

#noi dat widget

#tao khung thong tin
khung_tt = tk.LabelFrame (root, text='thong tin')
#tao vi tri cho khung thong tin
khung_tt.grid(row=0, column=0, padx=10, pady=10, sticky='n')
#Tao khung bieu do
khung_bd = tk.LabelFrame (root, text='bieu do')
#dat vi tri cho frame bieu do
khung_bd.grid(row=0, column=1,padx=10, pady=10)

#Label khong can doc lai -> viet gop
#Label hien thi o o khung_tt cho o o dang sau.
tk.Label (khung_tt, text = 'Ho ten').grid(row=0, column=0, padx=5,pady=8,sticky='w')

tk.Label (khung_tt, text = 'Can nang (kg)').grid(row = 1, column = 0, padx=5, pady=8,sticky='w')

tk.Label (khung_tt, text = 'Chieu cao (m)').grid(row=2, column=0, padx=5, pady=8, sticky='w')

# Entry can .get() ve sau nen can tach thanh 2 dong
# Cai nay la o de nhap text ropadxi dung get de day len bieu do.
o_ten = tk.Entry(khung_tt)
o_ten.grid(row=0, column=1, padx = 5, pady=8)
o_can = tk.Entry(khung_tt)
o_can.grid(row=1, column=1, padx=5, pady=8)
o_cao = tk.Entry(khung_tt)
o_cao.grid(row=2, column=1,padx=5, pady=8)


#Tao nut tinh BMI
tk.Button(khung_tt, text='Tinh BMI',command=tinh_bmi).grid (row=3, column=0, columnspan=2, pady=8)


nhan_kq = tk.Label(khung_tt, text="")
nhan_kq.grid(row=4,column=0, columnspan=2,pady=8)

#tao bieu luc dung giao dien

fig = Figure(figsize=(5, 4), dpi = 100)

ax = fig.add_subplot(111)

canvas = FigureCanvasTkAgg(fig, master = khung_bd)

canvas.get_tk_widget().pack()

    
root.mainloop()