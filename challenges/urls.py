from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('challenge/<int:challenge_id>/', views.challenge_detail, name='challenge-detail'),
    path('scoreboard/', views.scoreboard, name='scoreboard'),
]
