from django.urls import path
from .views import *

urlpatterns = [
    path('index/',index),
    path('about_us/',about_us),
    path('contact_us/',contact_us),
    path('home/',home),
    path('task/',list),
    path('task/form/',create),
    path('task/<pk>/',mark),
    path('task/<pk>/edit/',edit),
    path('task/<pk>/delete/',delete)
]