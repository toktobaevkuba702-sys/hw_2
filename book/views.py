from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime 

def about(request):
    return HttpResponse("Привет! Меня зовут Кубаныч, мне 18 лет, Я backend разработчик.")


def favorite_writers(request):
    return HttpResponse("Мои любимые писатели: Лев Толстой, Александр Пушкин.")


def current_datetime(request):
    now = datetime.now()
    return HttpResponse(f"Текущая дата и время: {now}")