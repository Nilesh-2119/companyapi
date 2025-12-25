from django.urls import path, include
from .views import *
from rest_framework import routers

ro = routers.DefaultRouter()
ro.register(r'companies', ComapanyViewSet)
ro.register(f'employee', EmployeeViewSer)

urlpatterns = [
    path('', include(ro.urls))
]