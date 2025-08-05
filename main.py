import os
from tkinter import Tk, Button, messagebox
from utils.sms_extractor import extract_sms

def main():
    janela = Tk()
    janela.title("Mini Cellebrite - Extrator de SMS")
    janela.geometry("300x120")

    btn = Button(janela, text="Extrair SMS do Android", command=extract_sms)
    btn.pack(pady=30)

    janela.mainloop()

if __name__ == "__main__":
    main()
