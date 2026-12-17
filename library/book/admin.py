from django.contrib import admin

from book.models import Book, BorrowRecord


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'author', 'isbn', 'category', 'total', 'status']
    list_filter = ['category', 'status']
    search_fields = ['title', 'author', 'isbn']


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ['id', 'book', 'reader', 'borrow_date', 'returned']
    list_filter = ['returned']
