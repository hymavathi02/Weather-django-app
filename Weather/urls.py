from django.urls import path

from Weather import views

urlpatterns = [
    path('',views.home,name="home")]