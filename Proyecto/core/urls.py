from django.urls import path
from . import views

urlpatterns = [

    path('', views.catalogo, name='home'), 
    path('catalogo/', views.catalogo, name='catalogo'),
    path('libro/<int:libro_id>/', views.detalle_libro, name='detalle_libro'),
    path('reserva/<int:libro_id>/', views.reserva_libro, name='reserva_libro'),

    path('accounts/registro/', views.registro, name='registro'),

    path('mis-reservas/', views.mis_reservas, name='mis_reservas'),

    path('perfil/', views.mi_perfil, name='mi_perfil'),
]