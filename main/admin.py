from django.contrib import admin
from .models import Book, Muallif


@admin.register(Muallif)
class MuallifAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'ism_uz',
        'ism_ru',
    )


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title_uz',
        'title_ru',
        'author',
        'published_year',
    )