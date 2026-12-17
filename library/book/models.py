from django.db import models


class Book(models.Model):
    """图书档案"""
    CATEGORY_CHOICES = [
        ('计算机', '计算机'),
        ('文学', '文学'),
        ('历史', '历史'),
        ('科技', '科技'),
        ('其他', '其他'),
    ]
    STATUS_AVAILABLE = 'available'
    STATUS_BORROWED = 'borrowed'
    STATUS_CHOICES = [
        (STATUS_AVAILABLE, '在馆'),
        (STATUS_BORROWED, '已借出'),
    ]

    title = models.CharField('书名', max_length=120)
    author = models.CharField('作者', max_length=64)
    isbn = models.CharField('ISBN', max_length=20, unique=True)
    category = models.CharField('分类', max_length=16, choices=CATEGORY_CHOICES, default='其他')
    total = models.IntegerField('馆藏数量', default=1)
    status = models.CharField('状态', max_length=16, choices=STATUS_CHOICES, default=STATUS_AVAILABLE)
    created_at = models.DateTimeField('录入时间', auto_now_add=True)

    class Meta:
        verbose_name = '图书'
        verbose_name_plural = '图书'
        ordering = ['-id']

    def __str__(self):
        return self.title

    @property
    def available_count(self):
        return self.total - self.borrowrecord_set.filter(returned=False).count()


class BorrowRecord(models.Model):
    """借阅记录"""
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name='图书')
    reader = models.CharField('读者', max_length=32)
    borrow_date = models.DateField('借出日期', auto_now_add=True)
    returned = models.BooleanField('是否归还', default=False)

    class Meta:
        verbose_name = '借阅记录'
        verbose_name_plural = '借阅记录'
        ordering = ['-id']

    def __str__(self):
        return f'{self.reader} 借《{self.book.title}》'
