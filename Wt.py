from tkinter import*
import io
import tkinter as tk
from geopy.geocoders import Nominatim
from tkinter import ttk,messagebox
from timezonefinder import TimezoneFinder
from datetime import datetime,timedelta
import requests
import pytz
from PIL import Image,ImageTk
from opencage.geocoder import OpenCageGeocode
import sys,os

def resource_path(relative_path):
    try:
        base_path=sys._MEIPASS
    except Exception:
        base_path=os.path.abspath(".")
    return os.path.join(base_path,relative_path)    

root=Tk()
root.title("Weather App")

root.geometry("1040x580+300+300")
bg_image=Image.open(resource_path("bg2.jpg"))
bkg_image=ImageTk.PhotoImage(bg_image)
bg_label=Label(root,image=bkg_image)
bg_label.place(x=0,y=0,relwidth=1,relheight=1)
root.resizable(False,False)

def run_all():
     getWeather()
     get_fore()

API_KEY="f2a858cb6860460f9d3054f2a0b313d8"
def getWeather():
    city=textfield.get()
    geocoder=OpenCageGeocode(API_KEY)
    results=geocoder.geocode(city)
    if results:
        result=results[0]
        lat=result['geometry']['lat']
        lng=result['geometry']['lng']
        timezone=result['annotations']['timezone']['name']

        timezone_label.config(text=f"{timezone}")
        long_lat.config(text=f"{round(lat,4)}°N\n{round(lng,4)}°E")

        clock=datetime.now(pytz.timezone(timezone))
        clock_label.config(text=f"{clock.strftime('%H:%M')}")
        cl1.config(text=f"{clock.strftime('%d-%m-%y')}")

        #weather
        api="https://api.openweathermap.org/data/2.5/weather?lat="+str(lat)+"&lon="+str(lng)+"&units=metric&exclude=hourly&appid=499b6976d55ee2a8edbcc0ee5c142bb8"
        json_data=requests.get(api).json()

        #current day
        temp=json_data['main']['temp']
        humidity=json_data['main']['humidity']
        pressure=json_data['main']['pressure']
        wind=json_data['wind']['speed']
        description=json_data['weather'][0]['description'].capitalize()
        
        t.config(text=(temp,"°C"))
        h.config(text=(humidity,"%"))
        p.config(text=(pressure,"hPa"))
        w.config(text=(wind,"m/s"))
        d.config(text=(description))
        
       
    else:
        timezone_label.config(text="City not found")
        long_lat.config(text="")
        
#icon
image_icon=PhotoImage(file=resource_path("logo.png"))
root.iconphoto(False,image_icon)

ig=Image.open(resource_path("Rect1.png"))
ig=ig.resize((220,120))
round_box=ImageTk.PhotoImage(ig)
Label(root,image=round_box,bg="#57adff").place(x=35,y=110)

#label
label1=Label(root,text="Temperature",font=('Helvetica',11),fg="white",bg="#203243")
label1.place(x=50,y=120)
label2=Label(root,text="Humidity",font=('Helvetica',11),fg="white",bg="#203243")
label2.place(x=50,y=140)
label3=Label(root,text="Pressure",font=('Helvetica',11),fg="white",bg="#203243")
label3.place(x=50,y=160)
label4=Label(root,text="Wind Speed",font=('Helvetica',11),fg="white",bg="#203243")
label4.place(x=50,y=180)
label5=Label(root,text="Description",font=('Helvetica',11),fg="white",bg="#203243")
label5.place(x=50,y=200)

#search
img=Image.open(resource_path("R3.png"))
img=img.resize((278,53))
search_image=ImageTk.PhotoImage(img)
myimage=Label(image=search_image,bg="#f7c736")
myimage.place(x=341,y=168)

img1=Image.open(resource_path("wth.png"))
img1=img1.resize((50,28))
wt_image=ImageTk.PhotoImage(img1)
weatherimg=Label(root,image=wt_image,bg="#203243")
weatherimg.place(x=348,y=177)

textfield=tk.Entry(root,justify="center",width=10,font=('poppins',20,'bold'),bg="#203244",border=0,fg="white")
textfield.place(x=400,y=180)
textfield.focus()

img2=Image.open(resource_path("schlogo.png"))
img2=img2.resize((40,40))
search_icon=ImageTk.PhotoImage(img2)
sch=Button(image=search_icon,borderwidth=0,cursor="hand2",bg="#203243",command=run_all)
sch.place(x=570,y=175)


#bottom box
frame=Frame(root,width=980,height=190,bg="#212120")
frame.pack(side=BOTTOM)

#boxes
f1=Image.open(resource_path("rect2.png"))
f1=f1.resize((280,145))
first=ImageTk.PhotoImage(f1)
f2=Image.open(resource_path("rect2cpy.png"))
f2=f2.resize((150,145))
second=ImageTk.PhotoImage(f2)

Label(frame,image=first,bg="#212120").place(x=20,y=20)
Label(frame,image=second,bg="#212120").place(x=320,y=20)
Label(frame,image=second,bg="#212120").place(x=480,y=20)
Label(frame,image=second,bg="#212120").place(x=640,y=20)
Label(frame,image=second,bg="#212120").place(x=800,y=20)


#clock
clock_label=Label(root,font=("Poppins",25,'bold'),fg="black",bg="#01c4ff")
clock_label.place(x=50,y=10)
cl1=Label(root,font=("Arial",15,'bold'),fg="black",bg="#01c4ff")
cl1.place(x=53,y=65)

#timezone
timezone_label=Label(root,font=("Helvetica",20,'bold'),fg="#F6FF4D",bg="#49d6f9")
timezone_label.place(x=780,y=10)

long_lat=Label(root,font=("Helvetica",15,'bold'),fg="white",bg="#49d6f9")
long_lat.place(x=830,y=50)

#THPWD
t=Label(root,font=("Helvetica",11),fg="white",bg="#203243")
t.place(x=150,y=120)
h=Label(root,font=("Helvetica",11),fg="white",bg="#203243")
h.place(x=150,y=140)
p=Label(root,font=("Helvetica",11),fg="white",bg="#203243")
p.place(x=150,y=160)
w=Label(root,font=("Helvetica",11),fg="white",bg="#203243")
w.place(x=150,y=180)
d=Label(root,font=("Helvetica",11),fg="white",bg="#203243")
d.place(x=140,y=200)

forecast_frames = []
forecast_labels = []
forecast_icons = []

for i in range(5):
    if i==0:
        frame = tk.Frame(root, bd=2,relief="groove",  bg="white", width=272, height=138)
        frame.place(x=56, y=415)   # horizontal placement
        day_label = tk.Label(frame, text="", font=("arial", 18, "bold"), bg="white")
        day_label.place(x=10,y=5)
        icon_label=tk.Label(frame,bg="white")
        icon_label.place(x=3,y=35)
        temp_label = tk.Label(frame, text="", font=("helvitica", 14,"bold"), bg="white")
        temp_label.place(x=140,y=80)
        desc_label = tk.Label(frame, text="", font=("helvitica", 15), bg="white")
        desc_label.place(x=100,y=40)
    else:
        frame = tk.Frame(root, bd=2,relief="groove",  bg="white", width=140, height=135)
        frame.place(x=197 + i*160, y=417)   # horizontal placement
        day_label = tk.Label(frame, text="", font=("arial", 15, "bold"), bg="white")
        day_label.place(x=5,y=5)
        icon_label=tk.Label(frame,bg="white")
        icon_label.place(x=1,y=65)
        temp_label = tk.Label(frame, text="", font=("helvitica", 12,"bold"), bg="white")
        temp_label.place(x=55,y=80)
        desc_label = tk.Label(frame, text="", font=("helvitica",12), bg="white")
        desc_label.place(x=10,y=40)
        
    forecast_frames.append(frame)
    forecast_labels.append((day_label, temp_label, desc_label))
    forecast_icons.append(icon_label)




def get_fore():
    City=textfield.get()
    forecast_url=f"https://api.openweathermap.org/data/2.5/forecast?q={City}&appid=499b6976d55ee2a8edbcc0ee5c142bb8&units=metric"
    response=requests.get(forecast_url)
    forecast_data=response.json()
    if response.status_code !=200 or "list" not in forecast_data:
        messagebox.showerror("Error","Could not find city")
        return
    forecasts = forecast_data["list"]

    # Taking forecast for every 8th hour
    for i in range(5):
        day_data = forecasts[i*8]  
        dt_txt = day_data["dt_txt"]
        date = datetime.strptime(dt_txt, "%Y-%m-%d %H:%M:%S")
        
        day_name = date.strftime("%A")
        temp = round(day_data["main"]["temp"], 1)
        desc = day_data["weather"][0]["description"].capitalize()
        icon_code=day_data["weather"][0]["icon"]
        
        # updating labels
        forecast_labels[i][0].config(text=day_name)
        forecast_labels[i][1].config(text=f"{temp} °C")
        forecast_labels[i][2].config(text=desc)
        icon_url=f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_data=requests.get(icon_url).content
        if i==0:
             img=Image.open(io.BytesIO(icon_data)).resize((90,90))
             tk_img=ImageTk.PhotoImage(img)
             forecast_icons[i].config(image=tk_img)
             forecast_icons[i].image=tk_img
        else:    
            img=Image.open(io.BytesIO(icon_data)).resize((50,50))
            tk_img=ImageTk.PhotoImage(img)
            forecast_icons[i].config(image=tk_img)
            forecast_icons[i].image=tk_img

               
root.mainloop()