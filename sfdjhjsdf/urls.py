from django.urls import path
from . import views

urlpatterns = [
    path('history/', views.history_index, name='history_index'),
    path('history/<int:year>/', views.history_detail, name='history_detail'),
    path('cities/', views.cities_view, name='cities'),
    path('cities/<str:city>/<int:year>/', views.city_detail, name='city_detail'),
]
