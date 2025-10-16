from rest_framework import serializers
from .models import Item, UserOrder

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = '__all__'
        extra_kwargs = {
            'name': {'help_text': 'Name of the item'},
            'quantity': {'help_text': 'Available stock for this item'},
        }

class UserOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserOrder
        fields = '__all__'
        

from django.contrib.auth.models import User


class UserSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    re_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id','username', 'email', 'first_name', 'password', 're_password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data['re_password']:
            raise serializers.ValidationError("Passwords do not match")
        return data

    def create(self, validated_data):
        validated_data.pop('re_password')
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            first_name=validated_data['first_name'],
            password=validated_data['password'],
        )
        return user

class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name']



from .models import UploadedImage

class UploadedImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = UploadedImage
        fields=['id','image','uploaded_at']
    
    def validate_image(self,image):
        allowed_types = ['image/jpeg','image/png','image/gif']
        max_file_size = 4*1024*1024  #4mb

        if image.content_type not in allowed_types:
            raise serializers.ValidationError("only jpeg,png,gif is allowed.")
        
        if image.size > max_file_size:
            raise serializers.ValidationError("image should not exceed 2mb")

        return image