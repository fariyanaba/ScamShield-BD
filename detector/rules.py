def check_scam_rules(message):

    warnings = []
    message = message.lower()

    scam_words = [
        'otp',
        'password',
        'pin',
        'urgent',
        'winner',
        'prize',
        'free money',
        'click here',
        'account blocked',
        'verify account',
        'send money',
        'বিকাশ',
        'নগদ',
        'ওটিপি',
        'পিন',
        'পুরস্কার',
        'লটারি',
        'জরুরি',
        'টাকা পাঠান'
    ]

    for word in scam_words:
        if word in message:
            warnings.append(
                'Suspicious word found: ' + word
            )

    suspicious_links = [
        'http://',
        'https://',
        'www.'
    ]

    for link in suspicious_links:
        if link in message:
            warnings.append(
                'Suspicious link detected'
            )
            break

    return warnings
