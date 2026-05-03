from django.urls import path
from . import views

app_name = 'vip'

urlpatterns = [
    # Dashboard FIRST
    path('dashboard/', views.vip_dashboard, name='dashboard'),

    # Services
    path('services/', views.manage_services, name='services'),
    path('services/add/', views.add_service, name='add_service'),

    # Bookings
    path('bookings/', views.manage_bookings, name='bookings'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),

    # Public list
    path('', views.vip_list, name='list'),

    # Detail LAST (IMPORTANT)
    path('<int:vip_id>/', views.vip_detail, name='detail'),
    path('<int:vip_id>/book/', views.book_service, name='book'),
]