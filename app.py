import requests
from tkinter import *
from tkinter import messagebox

API_KEY = "bd53655e35a8ace5aec54f08f8ae40c9"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather():
    city = city_entry.get()

    if city == "":
        messagebox.showerror("Error", "Please enter a city name")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data["cod"] != 200:
            messagebox.showerror("Error", "City not found")
            return

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        wind = data["wind"]["speed"]

        result.config(
            text=f"Temperature: {temp}°C\n"
                 f"Weather: {weather}\n"
                 f"Humidity: {humidity}%\n"
                 f"Wind Speed: {wind} m/s"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = Tk()
root.title("Weather App")
root.geometry("400x400")
root.config(bg="#87CEEB")

heading = Label(root, text="Weather App", font=("Arial", 22, "bold"), bg="#87CEEB")
heading.pack(pady=20)

city_entry = Entry(root, font=("Arial", 16))
city_entry.pack(pady=10)

search_btn = Button(root, text="Get Weather", font=("Arial", 14), command=get_weather)
search_btn.pack(pady=10)

result = Label(root, text="", font=("Arial", 14), bg="#87CEEB")
result.pack(pady=20)

root.mainloop()
