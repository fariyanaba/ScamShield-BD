from django.shortcuts import render

from .models import ScamMessage
from .rules import check_scam_rules
from .ml_model import predict_scam


def home(request):

    result = None
    message = ''
    warnings = []
    prediction = None
    confidence = None

    if request.method == 'POST':

        message = request.POST.get('message', '').strip()

        if message:

            # Rule-based detection
            warnings = check_scam_rules(message)

            # AI-based detection
            prediction, confidence = predict_scam(message)

            # Remove duplicate warnings
            warnings = list(dict.fromkeys(warnings))

            # Combine AI and rule-based results
            if prediction == 'Scam' and warnings:
                result = 'High Risk'

            elif prediction == 'Scam':
                result = 'Medium Risk'
                warnings.append(
                    'AI model detected possible scam.'
                )

            elif len(warnings) >= 2:
                result = 'High Risk'

            elif len(warnings) == 1:
                result = 'Medium Risk'

            else:
                result = 'Low Risk'

            # Save result in database
            ScamMessage.objects.create(
                message=message,
                result=result
            )

    return render(request, 'detector/home.html', {
        'result': result,
        'message': message,
        'warnings': warnings,
        'prediction': prediction,
        'confidence': confidence,
    })