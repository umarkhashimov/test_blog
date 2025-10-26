from django.shortcuts import redirect
from django.urls import reverse
from django.http import HttpResponseRedirect

class AuthRequiredMiddleware(object):
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        path = request.path    
        if path.startswith('/admin') or path.startswith('/login') or path.startswith('/register'):
            return response

        if not request.user.is_authenticated:
            return HttpResponseRedirect("/login")
        
        return response