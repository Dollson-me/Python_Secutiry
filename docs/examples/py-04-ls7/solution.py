import base64
secret = input('Enter your secret: ')
encoded = base64.b64encode(secret.encode()).decode()
decoded = base64.b64decode(encoded)
print('Encoded:', encoded)
print('Decoded:', decoded)
