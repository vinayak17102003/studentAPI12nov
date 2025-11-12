from .models import Student
from rest_framework import serializers

class StudenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
