from django.urls import path
from . import views

urlpatterns = [
     path('',views.login_wiew, name='login'),
     path('home/', views.home_view, name="home")]