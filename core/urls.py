from django.urls import path
from .views import HELLO , HI

urlpatterns = [    
    path("hello", HELLO.as_view()),
    path("hi", HI.as_view()),
]