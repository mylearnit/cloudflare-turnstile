from django.shortcuts import render
import requests
from django.http import JsonResponse
from django.conf import settings

def home(request):
    if request.method != "POST":
        return render(request,'home.html') 

    token = request.POST.get('cf-turnstile-response')
    remoteip = (
        request.META.get('HTTP_CF_CONNECTING_IP')
        or request.META.get('HTTP_X_FORWARDED_FOR')
        or request.META.get('REMOTE_ADDR')
    )

    if not token:
        return JsonResponse({"error": "Missing Turnstile token"}, status=400)

    data = {
        'secret': settings.TURNSTILE_SECRET_KEY,
        'response': token,
        'remoteip': remoteip,
    }

    verify_url = "https://challenges.cloudflare.com/turnstile/v0/siteverify"
    resp = requests.post(verify_url, data=data)
    result = resp.json()

    if not result.get("success"):
        return JsonResponse({"success": False, "error": result})
    
    # Do your logic here
    return JsonResponse({"success": True, "message": "success"})
    