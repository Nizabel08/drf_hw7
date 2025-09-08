from django.urls import path
from . import views

urlpatterns = [
    path('users/', views.user_list, name = 'user_list'),
    path('users/<int:pk>', views.user_detail, name = 'user_detail'),
    path('add/', views.add_user, name = 'add_user'),
    path('contact/', views.contact_view, name = 'contact'),
    path('thank_you/', views.thank_you_view, name='thank_you')
]
