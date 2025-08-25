import qrcode
from tkinter import Tk, Label, Entry, Button, Frame, messagebox
from PIL import ImageTk, Image

def generate_qr():
    data = url_input.get()
    if not data:
        messagebox.showerror("Error", "Please try again")
        return

    qr = qrcode.make(data)
    qr.save("qr_code.png")

    img = Image.open("qr_code.png")
    img = img.resize((250, 250))
    img_tk = ImageTk.PhotoImage(img)

    qr_display.config(image=img_tk)
    qr_display.image = img_tk

    messagebox.showinfo("QR Code Generated successfully!")

root = Tk()
root.title("ATHEX QR Generator")
frame = Frame(root)
frame.pack(pady=10)
Label(frame, text="welcome to the GUI QR CODE GENERATOR")
Label(frame, text="Enter URL/Text:").pack(side='left')

url_input = Entry(frame)
url_input.pack(side='top')

Button(frame, text="Generate QR", command=generate_qr).pack(side='bottom')

qr_display = Label(root)
qr_display.pack(pady=10)

root.mainloop()
