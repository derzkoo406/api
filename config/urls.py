
from django.contrib import admin
from django.urls import path,include
from django.contrib.auth import views as auth_views
from rest_framework.authtoken.views import obtain_auth_token

from accounts.views import LoginView, LogoutView, LoginWithJWT, RefreshTokenView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/',include([
        path('page/',include('page.urls')),
        path('api/auth/login/', LoginView.as_view(), name='login'),
        path('api/auth/logout/', LogoutView.as_view(), name='logout'),
        path('api/token/', obtain_auth_token, name='api_token_auth'),  # login uchun
        path('api/jwt/', LoginWithJWT.as_view(), name='api'),
        path('api/refresh/', RefreshTokenView.as_view(), name='refresh'),

    ]))
]
