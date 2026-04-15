from django.contrib import admin
from django.urls import path
from weather import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('api/forecast/', views.get_weather_forecast, name='forecast'),
    path('api/temperature/', views.get_weather_readings, name='temperature'),
    path('api/uv/', views.get_uv_index, name='uv'),
]