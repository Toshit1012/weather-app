import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

st.set_page_config(
    page_title="Weather App",                                                                           # Title Text
    page_icon="⛅️"                                                                                      # Text Icons
)

st.title("Weather App")                                                                                 # Site Heading
st.write("Enter your city Name and click the button to get the Weather")                                # Text to Tell what to do

city = st.text_input("Enter the City Name : ")
API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"      # Dynamic API URL

if st.button("Fetch Weather Data"):                                                                     # Button to get data
    response = requests.get(API_URL)
    
    if(response.status_code == 200):
        st.success("Data Fetched Successfully")
        data = response.json()
        
        name = data["name"]
        country = data["sys"]["country"]
        st.subheader(f"Weather data for {name},{country}")
        
        col1, col2, col3, col4 , col5 = st.columns(5)                                                    # create columns instead of lines
                
        col1.metric("Temperature : ",f"🌡️{data['main']['temp']}°C")
        col2.metric("Feels_Like : ", f"{data['main']['feels_like']}")
        col3.metric("Humidity ; ", f"💦{data['main']['humidity']}%")
        col4.metric("Wind Speed ; ", f"🍃{data['wind']['speed']}m/s")
        
        weather = data["weather"][0]["main"]
        col5.metric("Weather Condition : ", f"🌤️{weather}")
    
    else:
        st.error("Invalid city Name")