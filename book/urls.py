from django.urls import path
from . import views

urlpatterns = [
    path('about/', views.about),
    path('writers/', views.favorite_writers),
    path('datetime/', views.current_datetime),
]