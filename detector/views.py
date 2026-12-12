from django.shortcuts import render
from .models import ScamMessage


def home(request):
    result = None
    message = ''
    warnings = []

    if request.method == 'POST':
        message = request.POST.get('message', '').strip()

        scam_words = [
            'otp', 'password', 'pin',
            'urgent', 'winner', 'prize',
            'free money', 'click here'
        ]

        suspicious_links = ['http://', 'https://', 'www.']

        for word in scam_words:
            if word in message.lower():
                warnings.append('Suspicious word found: ' + word)

        for link in suspicious_links:
            if link in message.lower():
                warnings.append('Suspicious link detected')
                break

        if warnings:
            result = 'High Risk'
        else:
            result = 'Low Risk'

        if message:
            ScamMessage.objects.create(
                message=message,
                result=result
            )

    return render(request, 'detector/home.html', {
        'result': result,
        'message': message,
        'warnings': warnings
    })
