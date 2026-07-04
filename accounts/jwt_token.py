import jwt
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from config import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
import jwt

class CustomJWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None

        try:
            token_type, token = auth_header.split(' ')
            if token_type.lower() != 'bearer':
                raise AuthenticationFailed('Invalid token header')
        except ValueError:
            raise AuthenticationFailed('Token format noto‘g‘ri')

        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed('Token muddati tugagan')
        except jwt.InvalidTokenError:
            raise AuthenticationFailed('Token yaroqsiz')

        from django.contrib.auth.models import User
        try:
            user = User.objects.get(id=payload['user_id'])
        except User.DoesNotExist:
            raise AuthenticationFailed('Foydalanuvchi topilmadi')

        return (user, None)

class JWTUstudy(BaseAuthentication):
    def authenticate(self, request):
        auth_header=request.headers.get('Authorization')
        if not auth_header:
            return None
        print(auth_header)
        # try:
        token_type,token=auth_header.split(' ')
        if token_type.lower()!='bearer':
            raise AuthenticationFailed("Token xatokuuu")
        # except ValueError:
        #     raise AuthenticationFailed("Token farmat xato")
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed('Token muddati tugagan')
        except jwt.InvalidTokenError:
            raise AuthenticationFailed('Token yaroqsiz')

        from django.contrib.auth.models import User
        try:
            user = User.objects.get(id=payload['user_id'])
        except User.DoesNotExist:
            raise AuthenticationFailed('Foydalanuvchi topilmadi')

        return (user, None)

