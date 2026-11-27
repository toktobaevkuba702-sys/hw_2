
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from datetime import datetime
from .models import Book


def about(request):
    return HttpResponse("Привет! Меня зовут Кубаныч, мне 18 лет, Я backend разработчик.")


def favorite_writers(request):
    return HttpResponse("Мои любимые писатели: Лев Толстой, Александр Пушкин.")


def current_datetime(request):
    now = datetime.now()
    return HttpResponse(f"Текущая дата и время: {now}")


def book_list(request):
    books = Book.objects.all()

    return render(request, 'book/book_list.html', {
        'books': books
    })


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)

    return render(request, 'book/book_detail.html', {
        'book': book
    })
