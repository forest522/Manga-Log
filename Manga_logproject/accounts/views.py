from django.shortcuts import render

def login_view(request):
    return render(request, "accounts/login.html")

# ポートフォリオ画面を表示する
def portfolio_view(request):
    return render(request, "accounts/portfolio.html")
