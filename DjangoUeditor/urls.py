# -*- coding: utf-8 -*-
from django.urls import path
from .views import get_ueditor_controller

urlpatterns = [
    path('controller/', get_ueditor_controller),
]
