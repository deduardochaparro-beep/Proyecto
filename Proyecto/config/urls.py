from django.contrib import admin
from django.urls import path, include 
from django.conf import settings
from django.conf.urls.static import static

from core import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    
   
    path('accounts/', include('django.contrib.auth.urls')), 
    
    
    path('', views.catalogo, name='home'), 

    path('catalogo/', views.catalogo, name='catalogo'),

    path('libro/<int:libro_id>/', views.detalle_libro, name='detalle_libro'),

    path('reserva/<int:libro_id>/', views.reserva_libro, name='reserva_libro'),

    path('accounts/registro/', views.registro, name='registro'),

    path('mis-reservas/', views.mis_reservas, name='mis_reservas'),
    
    path('perfil/', views.mi_perfil, name='mi_perfil'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)