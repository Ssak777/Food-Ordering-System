from django.urls import path
from .import views

urlpatterns=[
    path('',views.food_list,name='food_list'),
    path('addf/', views.add_food,name='add_food'),
    path('edit/<int:pk>/',views.edit_food,name='edit_food'),
    path('delete/<int:pk>/',views.delete_food,name='delete_food'),
    path('cart/',views.cart,name='cart'),
    path('cart/add/<int:food_id>/',views.add_cart, name='add_cart'),
    path('register/',views.register, name='register'),
    path('login/',views.login_food, name='login_food'),
    path('logout/',views.user_logout,name='user_logout'),
    path('placeorder/',views.placeorder,name='placeorder'),
    path('history/',views.order_history,name='order_history'),
    path('detail/<int:order_id>/',views.order_details,name='order_details')
]


