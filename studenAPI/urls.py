from rest_framework import routers
from django.contrib import admin
from django.urls import path,include
from studentapp.studentviewset import StudentViewset

router = routers.DefaultRouter()
router.register(r'students',StudentViewset)

urlpatterns = [
    path('',include(router.urls)),
    path('admin/', admin.site.urls),
]
