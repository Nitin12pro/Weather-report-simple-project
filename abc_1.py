import streamlit as st
import requests
st.title("🌤️Weather Report")
city=st.text_input("Enter_city")
Country=st.sidebar.selectbox("Choose a country",["Australia","Nepal","England","Canada","Newzealand","Italy","Armenia","Russia","Portugal","Poland","Japan","Cyprus","India","Uk"] )
btn=st.button("Get  Started")
if btn:
    api_key="ffc593cd04d35395a56d8172c27eb426"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city},{Country}&appid={api_key}&units=metric"
    response=requests.get(url)
    data=response.json()
    if data.get("cod")==200:

        temp=data["main"]["temp"]
        desc=data["weather"][0]["description"]
        icon=data["weather"][0]["icon"]
        icon_url =f"http://openweathermap.org/img/wn/{icon}.png"
        st.image(icon_url)
        st.success("weather data found")
        st.write(f"**🌡️Temperature:**{temp}")
        st.write(f"**💭Condition:**{desc.capitalize( )}")


        # if weather and "cloud" in weather:
            # emoji="&#127783;&#65039"

        # if weather is "clear sky":
            # print("this is sunny")
        if "rain" in desc.lower():
         emoji="🌧️"
        elif"cloud" in desc.lower():
         emoji="💭"
        elif"sun" in desc.lower():
         emoji ="🌄"
        elif"snow" in desc.lower():
           emoji="☃️⛄"
        else:
           emoji="🌈"

        st.balloons() 

        

    else:
        st.write ("City is not found")
        st.write ("Counrty not found")