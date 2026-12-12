from django.shortcuts import render
from .models import ScamMessage


def home(request):
    result = None
    message = ''

    if request.method == 'POST':
        message = request.POST.get('message', '')

        if message:
            result = 'Message received'

            ScamMessage.objects.create(
                message=message,
                result=result
            )

    return render(request, 'detector/home.html', {
        'result': result,
        'message': message
    })
