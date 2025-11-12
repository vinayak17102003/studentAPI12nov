from .models import Student
from .serializers import StudenSerializer
from rest_framework import viewsets

class StudentViewset(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudenSerializer    
