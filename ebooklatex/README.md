## Kết nối giao diện dòng lệnh với docker

docker exec -it postgres_ebooklatex psql -U u123 -d database_ebooklatex

## tạo môi trường ảo

python -m venv venv

## kích hoạt môi trường ảo

venv\Scripts\activate

## đẩy tên các thư viện đã cài ra file

pip freeze > requirements.txt

## Lệnh này tạo ra thư mục migrations/ và tập tin alembic.ini.

alembic init migrations

## Tạo bản thảo Migration

alembic revision --autogenerate -m "Tao cac bang ban dau cho Ebook2LateX"

## Thực thi tạo bảng

alembic upgrade head
