from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_activity_dashboard, name='user_activity_dashboard'),
]