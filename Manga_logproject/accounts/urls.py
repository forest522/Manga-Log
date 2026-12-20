from django.urls import path
from . import views


urlpatterns = [
    path("login/", views.login_view, name="login"),

# ポートフォリオ画面へのURL設定
    path("portfolio/", views.portfolio_view, name="portfolio"),
]