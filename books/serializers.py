from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = "__all__"

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Цена должна быть больше 0")
        return value

    def validate(self, attrs):
        if not attrs.get("title"):
            raise serializers.ValidationError({"title": "Название обязательно"})
        if not attrs.get("author"):
            raise serializers.ValidationError({"author": "Автор обязателен"})
        return attrs
