# from django.shortcuts import render

from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status, filters
from rest_framework.authentication import BasicAuthentication
from rest_framework.decorators import api_view
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Product
from .pagination import CustomPagination
from .serializers import ProductListSerializers, ProductCreateSerializers, ProductSerializer


# # Create your views here.
# def get_product(request):
#     products=Product.objects.all()
#     context={
#         'products':products
#     }
#     return render(request,'product/list.html',context)

# class ProductListAPIView(APIView):
#     permission_classes = [IsAuthenticated,]
#     # authentication_classes = [BasicAuthentication]
#
#     def get(self,request,*args,**kwargs):
#         product=Product.objects.all()
#         serializers=ProductListSerializers(product,many=True)
#         return Response(serializers.data)
from django.contrib.postgres.search import TrigramSimilarity

from rest_framework import viewsets

from .models import Product

from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):

    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    filter_backends = [DjangoFilterBackend]

    filterset_fields = ['title', 'quantity']
    pagination_class = CustomPagination




    def get_queryset(self):
        print(self.request)

        search_query = self.request.query_params.get('search')

        queryset = Product.objects.all()

        if search_query:

            queryset = queryset.annotate(

                similarity=TrigramSimilarity('title', search_query)

            ).filter(similarity__gt=0.1).order_by('-similarity')

        return queryset

# def create_product(request):
#     if request.method=='POST':
#         form=ProductForm(request.POST)
#         if form.is_valid():
#             form.save()
#             retrun redirect('list')
#     else:
#         form=ProductForm()
#
#     return render(request,'product/list.html', {'form':form})


class ProductCreateAPIView(APIView):
    def post(self,request,*args,**kwargs):
        serializers=ProductCreateSerializers(data=request.data)
        if serializers.is_valid(raise_exception=True):
            serializers.save()
            return Response(serializers.data)
        return Response(serializers.data)


def detail_product(request,pk):
    product=Product.objects.get(pk=pk)
    context={
        'product':product
    }
    return render(request,'page.detail.html',context)

class ProductRetrieveAPIView(APIView):
    def get(self,reqeust,*args,**kwargs):
        pk=kwargs.get('pk')
        if pk:
            product = Product.objects.get(pk=pk)
            serializers = ProductListSerializers(product)
            return Response(serializers.data)

class ProductRetrieveUpdateAPIView(APIView):
    def put(self,request,*args,**kwargs):
        pk=kwargs.get('pk')
        if pk:
            product=Product.objects.get(pk=pk)
            serializer=ProductCreateSerializers(data=request.data,instance=product)
            if serializer.is_valid(raise_exception=True):
                serializer.save()
                return Response(serializer.data)

            return Response(serializer.data)

class ProductRetrieveDestroyAPIView(APIView):
    def delete(self, request, pk, format=None):
        article = get_object_or_404(Product, pk=pk)

        article.delete()

        # 3. Return a 204 No Content response confirming success
        return Response(
            {"message": "Ochdi dorilar hammasi ."},
            status=status.HTTP_204_NO_CONTENT
        )


# api_view CRUD
@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'GET':
        products = Product.objects.all()
        serializer = ProductSerializer(
        products, many=True)
        return Response(serializer.data)
    elif request.method=='POST':
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,
        status=status.HTTP_201_CREATED)



@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'GET':
        return Response(
        ProductSerializer(product).data)
    if request.method in ('PUT', 'PATCH'):
        partial = request.method == 'PATCH'
        serializer = ProductSerializer(
        product, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    product.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


class ProductDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Product, pk=pk)

    def get(self, request, pk):
        obj = self.get_object(pk)
        return Response(ProductSerializer(obj).data)

    def put(self, request, pk):
        serializer = ProductSerializer(
        self.get_object(pk), data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        serializer = ProductSerializer(
        self.get_object(pk),
        data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(
        status=status.HTTP_204_NO_CONTENT)



