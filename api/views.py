from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .serializers import StudentSerializer
from rest_framework.generics import GenericAPIView,ListCreateAPIView, RetrieveAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin
from .models import Student
from rest_framework.viewsets import ModelViewSet
# Create your views here.
# class StudentListView(APIView):
#     def get(self, request):
#         students=Student.objects.all()
#         serializer=StudentSerializer(students, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    
#     def post(self, request):
#         serializer = StudentSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)
    
# class StudentDetailView(APIView):
#     def get(self, request, pk):
#         try:
#             student=Student.objects.get(pk=pk)
#         except Student.DoesNotExist:
#             return Response(status=status.HTTP_200_OK)
        
#         serializer=StudentSerializer(student)
#         return Response(serializer.data,status=status.HTTP_200_OK)
    
#     def put(self, request, pk):
#         try:
#             student=Student.objects.get(pk=pk)
#         except Student.DoesNotExist:
#             return Response(status=status.HTTP_404_NOT_FOUND)
        
#         serializer=StudentSerializer(student, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def patch(self, request, pk):
#             try:
#                 student=Student.objects.get(pk=pk)
#             except Student.DoesNotExist:
#                 return Response(status=status.HTTP_404_NOT_FOUND)
            
#             serializer=StudentSerializer(student, data=request.data, partial=True)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data, status=status.HTTP_200_OK)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def delete (self, request, pk):
#         try:
#             student=Student.objects.get(pk=pk)
#         except: 
#             return Response(status=404)
#         student.delete()
#         return Response(status=204)

class StudentViewSet(ModelViewSet):
    queryset= Student.objects.all()
    serializer_class= StudentSerializer
    
