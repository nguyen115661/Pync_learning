import tkinter as tk

root = tk.Tk()
root.title("Khanh cho") #tao tieu de cho cua so app

root.geometry("400x200")    # cua so rong 400px cao 200px

def click():
    lbl.config(text="Clicked")


#fill = both expand = true  ->> pack cua bieu do bien thanh 1obj de gan vao
#Thiet lap thanh phan bieu do . dung layout = "tight"


# Truyen ten ham, khong co dau ngoac ()

#button
#tao button hien thi "clickme", khi an vao click no se goi / thuc hien command = click
btn = tk.Button(root, text = "Clickme", command = click)
btn.pack(pady=10)   
# pack:hien thi btn do len cua so | pady: cach tu tren xuong 10 don vi
#tao button
lbl = tk.Label(root, text = "Chua bam") #tao van ban tinh voi lbl(label) : chua bam
lbl.pack(pady=10)   #pady: cach tu tren xuong 10 don vi
root.mainloop()