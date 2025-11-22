from tkinter import *
from tkinter import PhotoImage, messagebox
import base64

window = Tk()
window.title("Top Secret")
window.geometry("500x100")
window.minsize(400,750)
window.config(padx=20, pady=20)
image = PhotoImage(file= "C:\\Users\\Arda6\\OneDrive\\Desktop\\pngtree-top-secret-icon-cartoon-style-png-image_1959361.png")
image_label = Label(window,image=image)
image_label.pack(side="top")

string_label = Label(text= "Enter your title")
string_label.config(fg="black", font=("Arial", 25))
string_label.pack()

title_entry = Entry(width=30)
title_entry.pack()

string_label2 = Label(text= "Enter your secret")
string_label2.config( fg="black", font=("Arial", 13))
string_label2.pack()

note_entry = Text(width=40,height=15)
note_entry.pack()

string_label3 = Label(text= "Enter master key")
string_label3.config(fg="black", font=("Arial", 13))
string_label3.pack()

masterkey_entry = Entry(width=40)
masterkey_entry.pack()

#not important
string_invisible = Label(text="")
string_invisible.config(fg="black", font=("Arial", 13))
string_invisible.pack()
def encrypt(text, key):
    if not key:
        return text
    text_bytes = text.encode("utf-8")
    key_bytes = key.encode("utf-8")
    xored = bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(text_bytes)])
    return base64.b64encode(xored).decode("utf-8")
def save_note():
    title = title_entry.get()
    note = note_entry.get("1.0", "end-1c")
    master = masterkey_entry.get()
    if not title or not note or not master:
        messagebox.showerror("Error", "There is empty places")
        return
    encrypted_note = encrypt(note, master)
    with open("demofile.txt", "a", encoding="utf-8") as file:
        file.write(f"{title}|||{encrypted_note}\n")
    messagebox.showinfo("Saved")
    print("Saved.")
def decrypt(cipher_text, key):
    if not key:
        return None
    try:
        xored = base64.b64decode(cipher_text.encode("utf-8"))
    except Exception:
        return None

    key_bytes = key.encode("utf-8")
    text_bytes = bytes([b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(xored)])

    try:
        return text_bytes.decode("utf-8")
    except Exception:
        return None


save_encrypt = Button(text="Save & Encrypt", command=save_note)
save_encrypt.config(fg="black", font=("Arial", 13))
save_encrypt.config(width=20, height=1)
save_encrypt.pack()

#not important
string_invisible2 = Label(text="")
string_invisible2.config(fg="black", font=("Arial", 13))
string_invisible2.pack()

def decrypt_note():
    title = title_entry.get()
    master = masterkey_entry.get()

    try:
        with open("demofile.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        messagebox.showerror("Error", "There is no note.")
        return

    encrypted_note = None

    for line in lines:
        line = line.strip()
        if not line:
            continue
        parts = line.split("|||", 1)
        if len(parts) != 2:
            continue
        file_title, file_cipher = parts
        if file_title == title:
            encrypted_note = file_cipher

    if encrypted_note is None:
        messagebox.showerror("Error", "There is no note.")
        return
    decrypted = decrypt(encrypted_note, master)
    note_entry.delete("1.0", "end")
    note_entry.insert("1.0", decrypted)
    messagebox.showinfo("Decrypted", "It is the note.")


decrypt_button = Button(text="Decrypt", fg="black", font=("Arial", 13), command=decrypt_note)
decrypt_button.pack()


window.mainloop()