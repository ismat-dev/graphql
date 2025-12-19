from rest_framework import serializers
from .models import *

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','name']

class LessonSerializers(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['title', 'description', 'category', 'url']