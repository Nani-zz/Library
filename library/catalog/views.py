from django.shortcuts import render
from django.http import Http404


# Демонстрационные данные книг
BOOKS = [
    {
        'id': 1,
        'title': 'Мастер и Маргарита',
        'author': 'Михаил Булгаков',
        'year': 1967,
        'price': 650,
        'description': 'Роман Михаила Булгакова о любви, добре, зле и человеческой природе.'
    },
    {
        'id': 2,
        'title': 'Преступление и наказание',
        'author': 'Фёдор Достоевский',
        'year': 1866,
        'price': 720,
        'description': 'Роман о нравственных переживаниях и внутренней борьбе человека.'
    },
    {
        'id': 3,
        'title': '1984',
        'author': 'Джордж Оруэлл',
        'year': 1949,
        'price': 590,
        'description': 'Антиутопический роман о тоталитарном обществе.'
    },
]


# Отображение списка книг
def book_list(request):
    return render(request, 'catalog/book_list.html', {
        'books': BOOKS
    })


# Отображение одной книги
def book_detail(request, book_id):
    book = next(
        (item for item in BOOKS if item['id'] == book_id),
        None
    )

    if book is None:
        raise Http404('Книга не найдена')

    return render(request, 'catalog/book_detail.html', {
        'book': book
    })