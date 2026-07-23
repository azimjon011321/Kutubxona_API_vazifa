from rest_framework import serializers
from .models import Book, Muallif


class MuallifSerializer(serializers.ModelSerializer):
    class Meta:
        model = Muallif
        fields = [
            'id',
            'ism_uz',
            'ism_ru',
            'bio_uz',
            'bio_ru',
        ]


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = [
            'id',
            'title_uz',
            'title_ru',
            'description_uz',
            'description_ru',
            'author',
            'published_year',
            'created_at',
        ]

    def to_representation(self, instance):
        data = super().to_representation(instance)

        request = self.context.get('request')

        lang = 'uz'

        if request:
            lang = request.query_params.get('lang', 'uz')

        if lang == 'ru':
            data['title'] = instance.title_ru
            data['description'] = instance.description_ru
        else:
            data['title'] = instance.title_uz
            data['description'] = instance.description_uz

        del data['title_uz']
        del data['title_ru']
        del data['description_uz']
        del data['description_ru']

        return data