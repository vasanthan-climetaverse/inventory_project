"""
from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Item,UserOrder
from .serializers import ItemSerializer,UserOrderSerializer

class ItemListCreateView(generics.ListCreateAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

class ItemRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

class UserOrderCreateView(generics.CreateAPIView):
    queryset = UserOrder.objects.all()
    serializer_class = UserOrderSerializer   


"""


import requests

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Item, UserOrder
from .serializers import ItemSerializer, UserOrderSerializer
from django.shortcuts import get_object_or_404
from drf_yasg.utils import swagger_auto_schema

from django.conf import settings
import google.generativeai as genai
import os
from dotenv import load_dotenv

#item
class ItemListCreateView(APIView):
    @swagger_auto_schema(operation_description="List all items", tags=['Items'])
    def get(self, request):
        items = Item.objects.all()
        serializer = ItemSerializer(items, many=True)
        return Response(serializer.data)
        
    @swagger_auto_schema(operation_description="Add an item", tags=['Items'])
    def post(self, request):
        serializer = ItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ItemRetrieveUpdateDestroyView(APIView):

    @swagger_auto_schema(operation_description="Get a Unique item for id", tags=['Items'])
    def get(self, request, pk):
        item = get_object_or_404(Item, pk=pk)
        serializer = ItemSerializer(item)
        return Response(serializer.data)

    @swagger_auto_schema(operation_description="Update an item", tags=['Items'])
    def put(self, request, pk):
        item = get_object_or_404(Item, pk=pk)
        serializer = ItemSerializer(item, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(operation_description="Delete an item", tags=['Items'])
    def delete(self, request, pk):
        item = get_object_or_404(Item, pk=pk)
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

#order

class UserOrderListCreateView(APIView):

    @swagger_auto_schema(operation_description="get all orders", tags=['Orders'])
    def get(self, request):
        orders = UserOrder.objects.all()
        serializer = UserOrderSerializer(orders, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(operation_description="Add an order", tags=['Orders'])
    def post(self, request):
        serializer = UserOrderSerializer(data=request.data)
        if serializer.is_valid():
            item = serializer.validated_data['item']
            order_quantity = serializer.validated_data['quantity']

            if item.quantity < order_quantity:
                return Response(
                    {"error": "Not enough stock available."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Reducing stock
            item.quantity -= order_quantity
            item.save()

            # Save order
            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserOrderRetrieveUpdateDestroyView(APIView):

    @swagger_auto_schema(operation_description="Get an order by id", tags=['Orders'])
    def get(self, request, pk):
        order = get_object_or_404(UserOrder, pk=pk)
        serializer = UserOrderSerializer(order)
        return Response(serializer.data)

    @swagger_auto_schema(operation_description="Update an order", tags=['Orders'])
    def put(self, request, pk):
        order = get_object_or_404(UserOrder, pk=pk)
        serializer = UserOrderSerializer(order, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(operation_description="Delete an order", tags=['Orders'])
    def delete(self, request, pk):  
        order = get_object_or_404(UserOrder, pk=pk)
        item = order.item
        item.quantity += order.quantity
        item.save()
        order.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# Configure Gemini once
load_dotenv()

# Configure Gemini with the API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Load the model
model = genai.GenerativeModel(model_name="gemini-2.5-flash")

class GeminiView(APIView):
    def post(self, request):
        prompt = request.data.get("prompt")
        if not prompt:
            return Response({"error": "Prompt is required."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            response = model.generate_content(prompt)
            return Response({"response": response.text})
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



from .serializers import UserSignupSerializer

class UserRegisterView(APIView):
    def post(self, request):
        serializer = UserSignupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

"""
class UserLoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                "token": token.key,
                "username": user.username,
                "email": user.email
            }, status=status.HTTP_200_OK)
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)
"""

from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

class UserLoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({"error": "Username and password are required."}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)

        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "username": user.username,
                "email": user.email
            }, status=status.HTTP_200_OK)

        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)




from .serializers import UserDetailSerializer
from rest_framework.permissions import IsAuthenticated

class CurrentUserView(APIView):
    permission_classes = [IsAuthenticated]  # Require JWT-authenticated user

    def get(self, request):
        
        user = request.user
        serializer = UserDetailSerializer(user)
        return Response(serializer.data)



from rest_framework.parsers import MultiPartParser,FormParser
from .models import UploadedImage
from .serializers import UploadedImageSerializer

class ImageUploadView(APIView):
    parser_classes = [MultiPartParser,FormParser]

    def post(self,request,*args,**kwargs):
        serializer= UploadedImageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
