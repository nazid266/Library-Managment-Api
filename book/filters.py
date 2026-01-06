from django_filters.rest_framework import FilterSet
from .models import Book

class BookFilterSet(FilterSet):
    class Meta:
        model=Book
        fields={
            'auther':{'exact'},  
            'title':{'exact'} ,
            'category':{'exact'}
        }