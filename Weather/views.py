import requests
from django.shortcuts import render
from Weather.models import SearchHistory   # ✅ fix app name (lowercase)
import os
from dotenv import load_dotenv

load_dotenv()

def home(request):
    weather_data = None
    error = None

    if request.method == "POST":
        city = request.POST.get("city")

        if city:   # ✅ prevent empty input
            API_KEY = os.getenv("API_KEY")
            url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'

            response = requests.get(url)
            data = response.json()

            if data.get("cod") == 200:   # ✅ safer check
                weather_data = {
                    "city": city,
                    "temperature": data['main']['temp'],
                    "condition": data['weather'][0]['description']
                }

                # ✅ save only valid city
                SearchHistory.objects.create(city=city)
            else:
                error = "City not found"
        else:
            error = "Please enter a city"   # ✅ handle empty input

    history = SearchHistory.objects.all().order_by("-searched_at")[:5]

    return render(request, 'home.html', {   # ✅ correct template path
        "weather": weather_data,
        "history": history,
        "error": error
    })