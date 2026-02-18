import tkinter
from tkinter import font
import requests

window=tkinter.Tk()
window.minsize(width=450,height=350)
window.title("Weather")

#Başlık
my_font = font.Font(family="Arial", size=20, weight="bold")
baslik_Label=tkinter.Label(text="Weather",pady="50",font=my_font)
baslik_Label.config(fg="purple")
baslik_Label.pack()

#il ismi
il_label=tkinter.Label(window,text="İl =",font=("Arial", 15, "bold"))
il_label.config(fg="purple")
il_label.place(x=140,y=105)

#il
my_entry=tkinter.Entry()
my_entry.place(x=175,y=110)

#ilçe ismi
ilce_label=tkinter.Label(window,text="İlçe =",font=("Arial", 15, "bold"))
ilce_label.config(fg="purple")
ilce_label.place(x=140,y=140)

#ilçe
my_entry1=tkinter.Entry()
my_entry1.place(x=195,y=145)

def hava_durumu_al():
    il=my_entry.get()
    ilce=my_entry1.get()


    if not il or not ilce:
        sonuc_label.config(text="Lütfen il ve ilçe giriniz:")
        return
    api_key = "Your api_key"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={ilce},{il},TR&appid={api_key}&units=metric&lang=tr"

    try:
        response = requests.get(url)
        data = response.json()

        if "main" not in data:
            sonuc_label.config(text="Konum bulunamadı.İl ve İlçe adını kontrol edin.")
            return

        sicaklik = data["main"]["temp"]
        aciklama = data["weather"][0]["description"]
        sonuc_label.config(text=f"{ilce} / {il}: {sicaklik}°C - {aciklama}")

    except Exception as e:
     sonuc_label.config(text="Bir hata oluştu.İnternet bağlantısını kontrol edin.")


#button
my_button=tkinter.Button(text="Sorgula",background="purple",width=13,command=hava_durumu_al)
my_button.place(x=183,y=190)

#Sonuc label
sonuc_label = tkinter.Label(window, font=("Arial", 12), bg="white")
sonuc_label.place(x=110,y=230)

window.mainloop()
