from django.urls import path
from rest_framework.routers import SimpleRouter

from page import views

from rest_framework import routers
from .views import  ProductViewSet

router = routers.SimpleRouter()
router.register(r'product', ProductViewSet)


urlpatterns=[
    # path('list/',views.ProductListAPIView.as_view()),
    path('post/',views.ProductCreateAPIView.as_view()),
    path('retrieve/<int:pk>/',views.ProductRetrieveAPIView.as_view()),
    path('update/<int:pk>/',views.ProductRetrieveUpdateAPIView.as_view()),
    path('destroy/<int:pk>/',views.ProductRetrieveDestroyAPIView.as_view()),

    #api_view CRUD path
    path('view/list/',views.product_list),
    path('view/edit/<int:pk>/',views.product_detail),
]
urlpatterns += router.urls
