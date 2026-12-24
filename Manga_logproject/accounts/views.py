from django.shortcuts import render

# ログイン画面を表示する
def login_view(request):
    return render(request, "accounts/login.html")

# ポートフォリオ画面を表示する
def portfolio_view(request):
    return render(request, "accounts/portfolio.html")

# アカウント登録画面を表示する
def register_view(request):
    return render(request, "accounts/register.html")  # accounts/register.htmlを使って画面を作り、その結果をブラウザに返してください
