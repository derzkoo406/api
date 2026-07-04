from datetime import timedelta, datetime

import jwt

from config import settings
import jwt
from datetime import datetime, timedelta
from django.conf import settings

def create_access_token(user_id):
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + timedelta(days=2),  # qisqa muddat
        'iat': datetime.utcnow(),
        'type': 'access'
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')


def create_refresh_token(user_id):
    payload = {
        'user_id': user_id,
        'exp': datetime.utcnow() + timedelta(days=1),  # uzoq muddat
        'iat': datetime.utcnow(),
        'type': 'refresh'
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')


def decode_token(token):
    return jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])

def create_jwt_token(user):
    payload={
        'username':user.username,
        'user_id':user.id,
        'exp':datetime.utcnow()+timedelta(minutes=2000),
        'iat':datetime.utcnow()
    }
    token=jwt.encode(payload,settings.SECRET_KEY,algorithm='HS256')
    return token