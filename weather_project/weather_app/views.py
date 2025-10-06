from django.shortcuts import render
from django.http import JsonResponse
import requests
import json
from datetime import datetime, timedelta
from .models import WeatherData

def index(request):
    # Your view logic here
    return render(request, 'weather_app/index.html')

def get_weather(request):
    if request.method == 'GET':
        city = request.GET.get('city', 'London')
        
        
        
        mock_data = {
            'city': city,
            'temperature': 22.5,
            'description': 'Partly Cloudy',
            'humidity': 65,
            'wind_speed': 5.2,
            'forecast': [
                {'date': (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d'), 'temperature': 23.1, 'description': 'Sunny'},
                {'date': (datetime.now() + timedelta(days=2)).strftime('%Y-%m-%d'), 'temperature': 21.8, 'description': 'Light Rain'},
                {'date': (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d'), 'temperature': 20.5, 'description': 'Cloudy'},
                {'date': (datetime.now() + timedelta(days=4)).strftime('%Y-%m-%d'), 'temperature': 22.7, 'description': 'Clear Sky'},
                {'date': (datetime.now() + timedelta(days=5)).strftime('%Y-%m-%d'), 'temperature': 19.8, 'description': 'Rainy'},
            ]
        }

                        
        
        # Save current weather to database
        WeatherData.objects.create(
            city=mock_data['city'],
            temperature=mock_data['temperature'],
            description=mock_data['description'],
            humidity=mock_data['humidity'],
            wind_speed=mock_data['wind_speed']
        )
        
        return JsonResponse(mock_data)

def weather_prediction(request):
    """
    View to display weather prediction for a city
    """
    if request.method == 'GET':
        city = request.GET.get('city', '')
        context = {'city': city}
        return render(request, 'weather_app/prediction.html', context)


