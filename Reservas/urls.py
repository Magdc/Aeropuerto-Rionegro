from django.urls import path
from . import views
from django.contrib import admin
app_name = 'vuelos'

urlpatterns = [
    path('registrar/', views.flight_create, name='registrar'),
    path('listar/', views.flight_list, name='listar'),
    path('estadisticas/', views.flight_stats, name='estadisticas'),
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),                 # zona de inicio
]
