from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q

from book.models import Book, BorrowRecord


def book_list(request):
    """图书列表：支持按书名、作者、ISBN 模糊搜索"""
    keyword = (request.GET.get('q') or '').strip()
    queryset = Book.objects.all()
    if keyword:
        queryset = queryset.filter(
            Q(title__icontains=keyword)
            | Q(author__icontains=keyword)
            | Q(isbn__icontains=keyword)
        )
    return render(request, 'book_list.html', {'book_list': queryset, 'q': keyword})


def book_add(request):
    """新增 / 编辑图书，POST 提交表单"""
    if request.method == 'GET':
        return render(request, 'book_add.html')

    title = request.POST.get('title', '').strip()
    author = request.POST.get('author', '').strip()
    isbn = request.POST.get('isbn', '').strip()
    category = request.POST.get('category', '其他')
    total = request.POST.get('total') or 1

    if not title or not author or not isbn:
        messages.error(request, '书名、作者、ISBN 不能为空')
        return render(request, 'book_add.html')

    if Book.objects.filter(isbn=isbn).exists():
        messages.error(request, '该 ISBN 已存在，图书不能重复录入')
        return render(request, 'book_add.html')

    try:
        total = int(total)
    except (TypeError, ValueError):
        total = 1

    Book.objects.create(title=title, author=author, isbn=isbn,
                        category=category, total=total)
    messages.success(request, '图书录入成功')
    return redirect('book_list')


def book_delete(request):
    """按主键删除图书"""
    book_id = request.GET.get('id')
    book = Book.objects.filter(pk=book_id).first()
    if book:
        book.delete()
        messages.success(request, '图书已删除')
    else:
        messages.error(request, '图书不存在或已被删除')
    return redirect('book_list')


def book_borrow(request):
    """借阅登记：登记一条未归还记录，图书置为已借出"""
    book_id = request.POST.get('book_id')
    reader = request.POST.get('reader', '').strip()
    book = Book.objects.filter(pk=book_id).first()

    if not book:
        messages.error(request, '图书不存在')
        return redirect('book_list')
    if not reader:
        messages.error(request, '读者姓名不能为空')
        return redirect('book_list')
    if book.available_count <= 0:
        messages.error(request, '该书已全部借出，暂无可借副本')
        return redirect('book_list')

    BorrowRecord.objects.create(book=book, reader=reader)
    if book.available_count == 0:
        book.status = Book.STATUS_BORROWED
        book.save(update_fields=['status'])
    messages.success(request, f'已为 {reader} 借出《{book.title}》')
    return redirect('book_list')


def book_return(request):
    """归还：把对应未归还记录标记为已归还"""
    record_id = request.POST.get('record_id')
    record = BorrowRecord.objects.filter(pk=record_id, returned=False).first()
    if not record:
        messages.error(request, '借阅记录不存在或已归还')
        return redirect('book_list')

    record.returned = True
    record.save(update_fields=['returned'])

    book = record.book
    if book.available_count > 0:
        book.status = Book.STATUS_AVAILABLE
        book.save(update_fields=['status'])
    messages.success(request, f'《{book.title}》已归还')
    return redirect('book_list')
