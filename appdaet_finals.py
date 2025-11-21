import requests
import customtkinter as custom

headers = {
	"x-rapidapi-key": "36426e197amsh3433a95acce18d6p19150cjsn7ae40952d555", #DO NOT PUBLICIZE THIS AT ALL
	"x-rapidapi-host": "sunrise-sunset-times.p.rapidapi.com"
}

sun_url = "https://sunrise-sunset-times.p.rapidapi.com/getSunTimes"

class SunriseSunset(custom.CTk):

    def __init__(self):
        super().__init__()

        self.title("Sunrise and Sunset Clock")
        self.geometry("500 x 800")

        self.header_title = custom.CTkLabel(self, text = "Sunrise & Sunset Clock App", width = 50, height = 50)
        self.header_title.pack(padx = 20, pady = 20)

        self.latitude = custom.CTkEntry(self, placeholder_text = "Latitude")
        self.latitude.pack(padx = 20, pady = 20)

        self.longitude = custom.CTkEntry(self, placeholder_text = "Longitude")
        self.longitude.pack(padx = 20, pady = 20)

        self.button = custom.CTkButton(self, text = "Submit Data", command = self.submit)
        self.button.pack(padx = 20, pady = 20)
    
    def submit(self):
        
        querystring = {
                    "longitude": self.longitude.get(),
                    "date":"2025-11-17",
                    "timeZoneId":"GMT+8",
                    "latitude": self.latitude.get()
                    }


        response = requests.get(sun_url, headers=headers, params=querystring)
        data = response.json()

        self.sunriseData = custom.CTkLabel(self, text =data['sunrise'])
        self.sunriseData.pack(padx = 20, pady = 20)

        self.sunsetData = custom.CTkLabel(self, text =data['sunset'])
        self.sunsetData.pack(padx = 20, pady = 20)


app = SunriseSunset()
app.mainloop()

    #print(data['sunrise'])
    #print(data['sunset'])
