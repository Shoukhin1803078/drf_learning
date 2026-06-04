from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from rest_framework.response import Response


from rest_framework import status
from rest_framework.views import APIView
from .models import Student, Teaching
from .serializers import StudentSerializer, TeachingSerializer
from django.shortcuts import get_object_or_404



import logging

logger = logging.getLogger(__name__)



# Create your views here.

def home(request):
    return JsonResponse({
        'message': 'Hello, World!'
        })

    # return HttpResponse('Hello, World!')
    # return Response({
    #         'message': 'Hello, World!'
    #     },status=status.HTTP_200_OK)




# ====================== Student CRUD ======================

class StudentListAPIView(APIView):
    """GET: List all students | POST: Create new student"""
    
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        # return Response(serializer.data)
        # return JsonResponse(serializer.data, safe=False)
        # return JsonResponse(serializer.data, safe=False, status=status.HTTP_200_OK)
        return Response({
            'message': 'Students fetched successfully',
            'students': serializer.data
        }, 
        status=status.HTTP_200_OK
        )


    def post(self, request):
        logger.info(f"POST request received with data: {request.data}")
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            # return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response({
                'message': 'Student created successfully',
                'student_data': serializer.data
            }, 
            status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDetailAPIView(APIView):
    """GET: Retrieve | PUT: Update | DELETE: Delete"""

    def get(self, request, pk):
        student = Student.objects.get(pk=pk)
        if not student:
            return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    def put(self, request, pk):
        student = Student.objects.get(pk=pk)
        if not student:
            return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        student = Student.objects.get(pk=pk)
        if not student:
            return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = StudentSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        student = self.get_object(pk)
        if not student:
            return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)
        
        student.delete()
        return Response({"message": "Student deleted successfully"}, status=status.HTTP_204_NO_CONTENT)





# ====================== Teaching CRUD ======================

class TeachingListAPIView(APIView):
    """GET: List all teachings | POST: Create new teaching"""
    
    def get(self, request):
        teachings = Teaching.objects.all()
        serializer = TeachingSerializer(teachings, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TeachingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TeachingDetailAPIView(APIView):
    """GET: Retrieve | PUT: Update | DELETE: Delete"""

    def get_object(self, pk):
        try:
            return Teaching.objects.get(pk=pk)
        except Teaching.DoesNotExist:
            return None

    def get(self, request, pk):
        teaching = self.get_object(pk)
        if not teaching:
            return Response({"error": "Teaching not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = TeachingSerializer(teaching)
        return Response(serializer.data)

    def put(self, request, pk):
        teaching = self.get_object(pk)
        if not teaching:
            return Response({"error": "Teaching not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = TeachingSerializer(teaching, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        teaching = self.get_object(pk)
        if not teaching:
            return Response({"error": "Teaching not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = TeachingSerializer(teaching, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        teaching = self.get_object(pk)
        if not teaching:
            return Response({"error": "Teaching not found"}, status=status.HTTP_404_NOT_FOUND)
        
        teaching.delete()
        return Response({"message": "Teaching deleted successfully"}, status=status.HTTP_204_NO_CONTENT)