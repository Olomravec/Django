from django.urls import path
from . import views

urlpatterns = [
	path('ulohy/', views.ulohy, name='ulohy'), 
    path('du2_vizitka/', views.vizitka, name='du2_vizitka'),
    path('du3_teplota/', views.du3_teplota, name='du3_teplota'),
    path("", views.du_index, name="du_index"),
]