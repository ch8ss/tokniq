from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/track/', views.track_request, name='track_request'),
]