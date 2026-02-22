from django.urls import path
from .views import AuthorView, BookView

urlpatterns = [
    path('Author/', AuthorView.as_view(), name='author'),
    path('Author/<int:pk>', AuthorView.as_view(), name='author_detail'),

    path('Book/', BookView.as_view(), name='book'),
    path('Book/<int:pk>', BookView.as_view(), name='book_detail'),
]
