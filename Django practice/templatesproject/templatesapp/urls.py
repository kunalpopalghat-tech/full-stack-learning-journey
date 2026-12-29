from django.urls import path 
from . import views

urlpatterns = [
    path('gethomepage/', views.gethomepage)

]