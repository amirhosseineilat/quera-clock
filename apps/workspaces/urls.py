from .views import LandingView, StatusView
from django.urls import path

app_name= "workspaces"

urlpatterns = [
    path('',LandingView.as_view(),name="landing"),
    path('status/',LandingView.as_view(),name="status"),
]