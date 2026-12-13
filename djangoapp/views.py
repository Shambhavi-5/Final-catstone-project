from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt

logger = logging.getLogger(__name__)

@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    username = data.get('userName')
    password = data.get('password')
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

@csrf_exempt
def logout_request(request):
    from django.contrib.auth import logout
    logout(request)
    return JsonResponse({"status": "Logged out"})

@csrf_exempt
def registration(request):
    from django.contrib.auth.models import User
    data = json.loads(request.body)
    username = data.get('userName')
    password = data.get('password')
    email = data.get('email')
    
    if User.objects.filter(username=username).exists():
        return JsonResponse({"status": "Username already exists"})
    
    user = User.objects.create_user(username=username, password=password, email=email)
    login(request, user)
    return JsonResponse({"userName": username, "status": "Registered"})