def user_settings(request):
    return {
        'username': request.COOKIES.get('username'),
        'theme': request.COOKIES.get('theme', 'light'),
        'language': 'en',
    }