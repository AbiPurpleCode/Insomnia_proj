from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),

    path('menu/', views.menu),
    path('order/', views.order),

    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='cart'),      

   path('increase/<str:coffee>/', views.increase_item),
   path('decrease/<str:coffee>/', views.decrease_item),

    path('admin-page/', views.admin_page),
    path('delete/<int:id>/', views.delete_order),

    path('login/', views.login_view),
    path('logout/', views.logout_view),
    path('update-status/<int:id>/', views.update_status),
]