from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
import requests,json

root=Tk()
root.title('Weather App')
root.geometry('400x400')

def clear():
    for widget in root.winfo_children():
        widget.destroy()

def image():
    img = Image.open("background.jpg")
    global bg
    bg=ImageTk.PhotoImage(img)
    img_label=Label(root,image=bg)
    img_label.place(relheight=1,relwidth=1)

def get_data():
    
    city=sel_city.get()
    api_key='bd5e4c4d4809d340f67d1b1f9f597b63'
    api_url=f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
    get_info=requests.get(api_url)
    data=get_info.json()
    pretty_info=json.dumps(data,indent=4)
    
    clear()
    image()
    temp=data['main']['temp']
    maxtemp=data['main']['temp_max']
    mintemp=data['main']['temp_min']
    pressure=data['main']['pressure']
    windspeed=data['wind']['speed']
    humidity=data['main']['humidity']

    res_label=Label(root,text=f'''City: {city}
Temperature: {temp}° C
Maximum Temperature: {maxtemp}° C
Minimum Temperature: {mintemp}° C
Pressure: {pressure} hPa
Wind speed: {windspeed} m/s
Humidity: {humidity}%
''',bg='Dark Blue',fg='White',font=('Arial',18))
    res_label.pack(pady=50)

image()
head_label=Label(root,text='Weather App',bg='Black',fg='White',font=('Arial',24))
head_label.pack(pady=10)

sel_label=Label(root,text='Select a city',bg='White',fg='Black',font=('Arial',24))
sel_label.pack(pady=10)

cities=['Goa','Coimbatore','Chennai','Bangalore','Delhi','Lucknow']
sel_city=ttk.Combobox(root,values=cities,width=30,height=30)
sel_city.pack(pady=10)

get_btn=Button(root,text='Get Weather',bg='Violet',fg='White',height=2,command=get_data)
get_btn.pack(pady=10)


root.mainloop()

#JSON Data
# {
#     "coord": {
#         "lon": 77.6033,
#         "lat": 12.9762
#     },
#     "weather": [
#         {
#             "id": 802,
#             "main": "Clouds",
#             "description": "scattered clouds",
#             "icon": "03n"
#         }
#     ],
#     "base": "stations",
#     "main": {
#         "temp": 26.26,
#         "feels_like": 26.26,
#         "temp_min": 25.8,
#         "temp_max": 26.84,
#         "pressure": 1011,
#         "humidity": 78,
#         "sea_level": 1011,
#         "grnd_level": 912
#     },
#     "visibility": 6000,
#     "wind": {
#         "speed": 5.14,
#         "deg": 100
#     },
#     "clouds": {
#         "all": 40
#     },
#     "dt": 1778253192,
#     "sys": {
#         "type": 1,
#         "id": 9205,
#         "country": "IN",
#         "sunrise": 1778199981,
#         "sunset": 1778245550
#     },
#     "timezone": 19800,
#     "id": 1277333,
#     "name": "Bengaluru",
#     "cod": 200
# }