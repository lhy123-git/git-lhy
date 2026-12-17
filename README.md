# git-lhy

软件开发框架课程项目集合，技术栈 Django + MySQL（pymysql）。

## 目录

- `myapp/`：用户管理系统（列表 / 新增 / 删除）
- `library/`：图书管理系统（图书列表、搜索、新增、删除、借阅归还），运行说明见 `library/README.md`
- `reports/`：课程实验报告（Word）

## 本地运行（图书管理系统）

```bash
cd library
pip install django pymysql
python manage.py makemigrations book
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```
