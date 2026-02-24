import streamlit as st
import requests
import google.generativeai as genai
from config import WEATHER_API_KEY, GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel('gemini-2.5-flash')

st.title("AI Weather Assistant")
st.caption("Powered by Google Gemini!")

city = st.text_input("City:", "Pune")
if st.button("Get Weather") and city:

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    weather = requests.get(url).json()

    temp = weather['main']['temp']
    desc = weather['weather'][0]['description']
    humidity = weather['main']['humidity']

    # Show weather
    col1, col2 = st.columns(2)
    col1.metric("Temperature", f"{temp}°C")
    col2.metric("Humidity", f"{humidity}%")
    st.write(f"**{desc.title()}**")

    # Gemini AI advice
    prompt = f"Pune weather: {temp}°C, {desc}, {humidity}% humidity. Give friendly outfit/activity advice."

    with st.spinner("Gemini thinking..."):
        response = model.generate_content(prompt)

    st.success("**Gemini Advice:**")
    st.markdown(response.text)
