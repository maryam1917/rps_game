from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='game-index'),
    path('play/', views.play, name='game-play'),
    path('reset/', views.reset, name='game-reset'),
]
