from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model= Student
        fields= '__all__'
        
    def validate_phone_number(self,value):
        if not value.isdigit() or len(value) !=10:
            raise serializers.ValidationError("Phone number must be a 10-digit number.")
        return value
    
    def validate(self,data):
        if"first_name" in data and "last_name" in data:
            if data.get("first_name").lower()== data.get("last_name").lower():
                raise serializers.ValidationError("First name and last name cannot be same.")
            return data