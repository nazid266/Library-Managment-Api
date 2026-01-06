from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Book,Auther,Category,Member,Borrow
from .serializers import BookSerializer,AutherSerializer,CategorySerializer,MemberSerializer,BorrowSerializer,ReturnSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from .filters import BookFilterSet
# Create your views here.

class BookViewSet(ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=BookSerializer
    filter_backends=[DjangoFilterBackend,SearchFilter]
    #filterset_fields=['title','auther_id','availability_status']
    filterset_class=BookFilterSet
    search_fields=['title']
    
class AutherViewSet(ModelViewSet):
    queryset=Auther.objects.all()
    serializer_class=AutherSerializer
    
class CategoryViewSet(ModelViewSet):
    queryset=Category.objects.all()
    serializer_class=CategorySerializer
    
class MemberViewSet(ModelViewSet):
    queryset=Member.objects.all()
    serializer_class=MemberSerializer

class BorrowViewSet(ModelViewSet):
    queryset=Borrow.objects.all()
    serializer_class=BorrowSerializer
    
class ReturnViewSet(ModelViewSet):
    queryset=Borrow.objects.all()
    serializer_class=ReturnSerializer
    