from django.db import models


class Muallif(models.Model):
    ism_uz = models.CharField(max_length=100)
    ism_ru = models.CharField(max_length=100)

    bio_uz = models.TextField(blank=True)
    bio_ru = models.TextField(blank=True)

    def __str__(self):
        return self.ism_uz


class Book(models.Model):
    title_uz = models.CharField(max_length=200)
    title_ru = models.CharField(max_length=200)

    description_uz = models.TextField(blank=True)
    description_ru = models.TextField(blank=True)

    author = models.ForeignKey(
        Muallif,
        on_delete=models.CASCADE,
        related_name='books'
    )

    published_year = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title_uz