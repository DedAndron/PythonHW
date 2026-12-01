from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rules/', views.rules, name='rules'),
    path('statistics/', views.statistics, name='statistics'),
    path('delete-name/', views.delete_name, name='delete_name'),
    path('change-theme/', views.change_theme, name='change_theme'),
    path('change-language/', views.change_language, name='change_language'),
]