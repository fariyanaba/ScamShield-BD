def check_scam_rules(message):

    warnings = []
    message = message.lower()

    scam_patterns = {
        'OTP request': [
            'otp',
            'ওটিপি',
            'one time password'
        ],

        'Password request': [
            'password',
            'পাসওয়ার্ড'
        ],

        'PIN request': [
            'pin',
            'পিন'
        ],

        'Urgent message': [
            'urgent',
            'immediately',
            'জরুরি',
            'এখনই',
            'তাড়াতাড়ি'
        ],

        'Prize or lottery offer': [
            'winner',
            'prize',
            'lottery',
            'পুরস্কার',
            'লটারি',
            'জিতেছেন'
        ],

        'Free money offer': [
            'free money',
            'free gift',
            'ফ্রি টাকা',
            'ফ্রি উপহার'
        ],

        'Suspicious account activity': [
            'account blocked',
            'account is blocked',
            'account closed',
            'account is closed',
            'verify account',
            'একাউন্ট বন্ধ',
            'অ্যাকাউন্ট বন্ধ',
            'যাচাই করুন'
        ],

        'Money transfer request': [
            'send money',
            'transfer money',
            'টাকা পাঠান',
            'টাকা দিন'
        ]
    }

    for category, words in scam_patterns.items():

        for word in words:

            if word in message:

                warnings.append(
                    '⚠️ ' + category + ': ' + word
                )

                break

    suspicious_links = [
        'http://',
        'https://',
        'www.'
    ]

    for link in suspicious_links:

        if link in message:

            warnings.append(
                '⚠️ Suspicious website link detected'
            )

            break

    return warnings