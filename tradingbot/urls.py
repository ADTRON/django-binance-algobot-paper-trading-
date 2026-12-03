from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('api/trades/', views.api_trades, name='api_trades'),
    path('api/toggle/', views.toggle_bot, name='toggle_bot'),
]