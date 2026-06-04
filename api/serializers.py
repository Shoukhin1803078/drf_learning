from rest_framework import serializers
from .models import Teaching
from .models import Student

class TeachingSerializer(serializers.ModelSerializer):
    class Meta:
        model= Teaching
        # fields= '__all__'
        # fields= ['id', 'name', 'course_name', 'course_description', 'course_duration', 'course_price']
        fields = ['id', 'name', 'course_name']
        # read_only_fields = ['id', 'created_at', 'updated_at']


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        # fields = ['id', 'name', 'email']
        fields = '__all__'
        # read_only_fields = ['id', 'created_at']