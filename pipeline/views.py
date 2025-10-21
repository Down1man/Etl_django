from django.http import JsonResponse

def index(request):
    return JsonResponse({'status': 'ok', 'note': 'Run pipeline using management command: python manage.py run_pipeline'})
