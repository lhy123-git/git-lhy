from django.test import TestCase

from book.models import Book, BorrowRecord


class BookModelTest(TestCase):
    def test_create_book(self):
        book = Book.objects.create(title='Django 实战', author='张三', isbn='9787000000001', total=2)
        self.assertEqual(book.available_count, 2)
        self.assertEqual(book.status, Book.STATUS_AVAILABLE)

    def test_borrow_decreases_available(self):
        book = Book.objects.create(title='Python 基础', author='李四', isbn='9787000000002', total=1)
        BorrowRecord.objects.create(book=book, reader='王五')
        self.assertEqual(book.available_count, 0)
