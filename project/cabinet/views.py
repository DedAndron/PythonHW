from django.shortcuts import render, redirect


def home(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()

        if name:
            response = redirect('home')
            response.set_cookie(
                'username',
                name,
                max_age=7 * 24 * 60 * 60
            )
            return response

    return render(request, 'cabinet/home.html')


def delete_name(request):
    response = redirect('home')
    response.delete_cookie('username')
    return response


def change_theme(request):
    if request.method == 'POST':
        theme = request.POST.get('theme')

        if theme in ['light', 'dark']:
            response = redirect('home')
            response.set_cookie(
                'theme',
                theme,
                max_age=365 * 24 * 60 * 60
            )
            return response

    return redirect('home')


def change_language(request):
    if request.method == 'POST':
        language = request.POST.get('language')

        if language in ['uk', 'en']:
            response = redirect(request.META.get('HTTP_REFERER', '/'))
            response.set_cookie(
                'language',
                language,
                max_age=365 * 24 * 60 * 60
            )
            return response

    return redirect('home')


def rules(request):
    if request.method == 'POST':
        response = redirect('home')
        response.set_cookie(
            'accepted_rules',
            'true',
            max_age=365 * 24 * 60 * 60
        )
        return response

    return render(request, 'cabinet/rules.html')


def statistics(request):
    return render(request, 'cabinet/statistics.html', {
        'visit_count': getattr(request, 'visit_count', 0),
        'last_visit': getattr(request, 'last_visit', None),
    })