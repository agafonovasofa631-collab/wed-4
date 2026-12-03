from django.shortcuts import render
from django.http import HttpResponse

from .models import Product


def index(request):

    products = Product.objects.all()

    context = {
        'products': products,  # Передаем их в шаблон под именем products
        'title': 'Список товаров',  # Меняем заголовок
    }

    return render(request, 'news/index.html', context)


def test(request):
    return HttpResponse('<h1>Тестовая страница</h1>')
