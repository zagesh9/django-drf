from django.shortcuts import render
from api_fbv.models import Student
from rest_framework.views import APIView
from api_fbv.serializers import StudentSerializer
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework import status

# Create your views here.
class StudentView(APIView):
    def get(self,request):
        stu=Student.objects.all()
        serializer=StudentSerializer(stu,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

class StudentDetailView(APIView):
    def get(self,request,pk):
        stu=get_object_or_404(Student,pk=pk)
        serializer=StudentSerializer(stu)
        return Response(serializer.data)
    
    def put(self,request,pk):
        stu=get_object_or_404(Student,pk=pk)
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk):
        stu=get_object_or_404(Student,pk=pk)
        stu.delete()
        return Response({'message': 'Student deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
                