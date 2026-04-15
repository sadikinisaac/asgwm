import requests
import json
from django.shortcuts import render
from django.http import JsonResponse
from django.core.cache import cache
from datetime import datetime

def index(request):
    """Render the main map page"""
    return render(request, 'weather/index.html')

def get_weather_forecast(request):
    """
    Get 2-hour weather forecast from Singapore government API
    """
    
    # Try to get from cache first (cache for 5 minutes)
    cache_key = 'singapore_weather_forecast'
    cached_data = cache.get(cache_key)
    
    if cached_data:
        return JsonResponse(cached_data, safe=False)
    
    try:
        # Call Singapore government API (no API key required!)
        url = "https://api.data.gov.sg/v1/environment/2-hour-weather-forecast"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            # Extract area metadata (coordinates for each region)
            area_metadata = data.get('area_metadata', [])
            
            # Extract forecast data
            items = data.get('items', [])
            if items:
                forecasts = items[0].get('forecasts', [])
                update_timestamp = items[0].get('update_timestamp', '')
            else:
                forecasts = []
                update_timestamp = ''
            
            # Combine area coordinates with forecasts
            result = {
                'success': True,
                'areas': area_metadata,
                'forecasts': forecasts,
                'update_time': update_timestamp,
                'source': 'data.gov.sg'
            }
            
            # Cache for 5 minutes (300 seconds)
            cache.set(cache_key, result, 300)
            
            return JsonResponse(result)
        else:
            return JsonResponse({
                'success': False,
                'error': f'API returned status {response.status_code}'
            })
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })

def get_weather_readings(request):
    """
    Get real-time weather readings from Singapore weather stations
    """
    
    cache_key = 'singapore_weather_readings'
    cached_data = cache.get(cache_key)
    
    if cached_data:
        return JsonResponse(cached_data, safe=False)
    
    try:
        url = "https://api.data.gov.sg/v1/environment/air-temperature"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            stations = data.get('metadata', {}).get('stations', [])
            
            items = data.get('items', [])
            if items:
                readings = items[0].get('readings', [])
                timestamp = items[0].get('timestamp', '')
            else:
                readings = []
                timestamp = ''
            
            result = {
                'success': True,
                'stations': stations,
                'readings': readings,
                'update_time': timestamp,
                'source': 'data.gov.sg'
            }
            
            cache.set(cache_key, result, 300)
            return JsonResponse(result)
        else:
            return JsonResponse({
                'success': False,
                'error': f'API returned status {response.status_code}'
            })
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })

def get_uv_index(request):
    """
    Get UV Index for Singapore
    """
    
    cache_key = 'singapore_uv_index'
    cached_data = cache.get(cache_key)
    
    if cached_data:
        return JsonResponse(cached_data, safe=False)
    
    try:
        url = "https://api.data.gov.sg/v1/environment/uv-index"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            items = data.get('items', [])
            if items:
                result = {
                    'success': True,
                    'uv_index': items[0].get('data', []),
                    'timestamp': items[0].get('timestamp', ''),
                    'source': 'data.gov.sg'
                }
            else:
                result = {'success': True, 'uv_index': [], 'message': 'No data available'}
            
            cache.set(cache_key, result, 300)
            return JsonResponse(result)
        else:
            return JsonResponse({
                'success': False,
                'error': f'API returned status {response.status_code}'
            })
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })