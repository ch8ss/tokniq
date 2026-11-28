import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import APIRequest


@csrf_exempt
def track_request(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST method required'}, status=405)

    try:
        data = json.loads(request.body)

        api_request = APIRequest.objects.create(
            model_name=data['model_name'],
            input_tokens=data['input_tokens'],
            output_tokens=data['output_tokens'],
            latency_ms=data['latency_ms'],
            cost_usd=data['cost_usd'],
        )

        return JsonResponse({
            'message': 'Request tracked successfully',
            'total_tokens': api_request.total_tokens,
        }, status=201)

    except (KeyError, ValueError, TypeError):
        return JsonResponse({'error': 'Invalid request data'}, status=400)
from django.shortcuts import render


def home(request):
    return render(request, 'dashboard/home.html')