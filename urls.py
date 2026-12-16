from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.landing, name="landing"),
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(
        template_name="core/login.html", redirect_authenticated_user=True), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("analyze/", views.upload, name="upload"),
    path("result/<str:doc_id>/", views.result, name="result"),
    path("history/", views.dashboard, name="dashboard"),
    path("delete/<str:doc_id>/", views.delete, name="delete"),
]
