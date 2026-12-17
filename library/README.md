# 图书管理系统（Django + MySQL）

课程设计自主定题项目，沿用现有项目技术栈：Django 4.2 + MySQL（pymysql）。

## 功能

- 图书列表：按书名 / 作者 / ISBN 模糊搜索，展示馆藏数量与可借副本
- 新增图书：录入书名、作者、ISBN、分类、馆藏数量，ISBN 唯一校验
- 删除图书：按主键删除
- 借阅登记：填写读者后借阅，自动扣减可借副本，全部借出时状态置为“已借出”
- 归还处理：把未归还记录标记为已归还，图书状态恢复为“在馆”
- Django 后台 `/admin/` 管理图书与借阅记录

## 目录结构

```
library/
├── manage.py
├── library_project/
│   ├── __init__.py        # pymysql 注册
│   ├── settings.py        # MySQL 配置
│   ├── urls.py
│   ├── wsgi.py / asgi.py
├── book/
│   ├── models.py          # Book、BorrowRecord
│   ├── views.py
│   ├── admin.py
│   ├── tests.py
├── templates/
│   ├── book_list.html
│   ├── book_add.html
```

## 运行步骤

1. 先在 MySQL 中建库：

```sql
CREATE DATABASE library_management DEFAULT CHARACTER SET utf8mb4;
```

2. 安装依赖并执行迁移：

```bash
pip install django pymysql
python manage.py makemigrations book
python manage.py migrate
```

3. 创建后台管理员并启动：

```bash
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
```

访问地址：

- 图书列表：http://127.0.0.1:8000/book/list/
- 后台：http://127.0.0.1:8000/admin/

## 模型说明

- `Book`：书名、作者、ISBN（唯一）、分类、馆藏总数、状态（在馆 / 已借出）
- `BorrowRecord`：图书外键、读者、借出日期、是否归还；可借副本数 = 馆藏总数 - 未归还记录数
