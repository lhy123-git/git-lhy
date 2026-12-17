from django.contrib import admin
from django.urls import path
from book import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('book/list/', views.book_list, name='book_list'),
    path('book/add/', views.book_add, name='book_add'),
    path('book/delete/', views.book_delete, name='book_delete'),
    path('book/borrow/', views.book_borrow, name='book_borrow'),
    path('book/return/', views.book_return, name='book_return'),
]
