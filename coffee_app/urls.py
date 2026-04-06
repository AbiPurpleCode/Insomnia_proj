from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('menu/', views.menu),
    path('order/', views.order),
    path('admin-page/', views.admin_page),
    path('delete/<int:id>/', views.delete_order),
]