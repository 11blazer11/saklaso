from django.shortcuts import render
from .models import Author, Book
from .serializer import AuthorSerializer, BookSerializer
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (
    RetrieveModelMixin,
    CreateModelMixin,
    ListModelMixin,
    DestroyModelMixin,
    UpdateModelMixin,
)

class AuthorView(RetrieveModelMixin,
                 ListModelMixin,
                 CreateModelMixin,
                 GenericAPIView):
    
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

    def get(self, request, pk=None, *args, **kwargs):
        if pk:
            return self.retrieve(request, *args, **kwargs)
        return self.list(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
    
class BookView(RetrieveModelMixin,
                 ListModelMixin,
                 CreateModelMixin,
                 DestroyModelMixin,
                 GenericAPIView):
    
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get(self, request, pk=None, *args, **kwargs):
        if pk:
            return self.retrieve(request, *args, **kwargs)
        return self.list(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
    
    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)