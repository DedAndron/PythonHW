from django.utils import timezone
import time
from django.http import HttpResponse
from django.shortcuts import redirect


class VisitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            visits = int(request.COOKIES.get('visit_count', 0))
        except (ValueError, TypeError):
            visits = 0

        visits += 1
        request.visit_count = visits

        response = self.get_response(request)

        response.set_cookie(
            'visit_count',
            visits,
            max_age=30 * 24 * 60 * 60
        )

        return response

class LastVisitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.last_visit = request.COOKIES.get('last_visit')

        response = self.get_response(request)

        response.set_cookie(
            'last_visit',
            timezone.now().isoformat(),
            max_age=30 * 24 * 60 * 60
        )

        return response

class RulesMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        allowed_paths = ['/rules/']

        if (
            not request.COOKIES.get('accepted_rules')
            and request.path not in allowed_paths
            and not request.path.startswith('/static/')
        ):
            return redirect('rules')

        return self.get_response(request)

class RateLimitMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        now = int(time.time())

        try:
            window_start = int(request.COOKIES.get('rate_window', 0))
            request_count = int(request.COOKIES.get('rate_count', 0))
        except (ValueError, TypeError):
            window_start = 0
            request_count = 0

        if now - window_start >= 60:
            window_start = now
            request_count = 0

        request_count += 1

        if request_count > 10:
            response = HttpResponse(
                'Too many requests. Please try again later.',
                status=429
            )
        else:
            response = self.get_response(request)

        response.set_cookie('rate_window', window_start, max_age=60)
        response.set_cookie('rate_count', request_count, max_age=60)

        return response
