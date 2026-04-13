FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install django pymysql mysqlclient

CMD ["python3", "manage.py", "runserver", "0.0.0.0:8000"]
