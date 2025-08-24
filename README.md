1) Скачиваем файл csv для нашей работы:
wget https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv

2) Запускаем docker с PostgreSQL локально на компьютере 
sudo docker run -it \
-e POSTGRES_USER="root" \
-e POSTGRES_PASSWORD="root" \
-e POSTGRES_DB="ny_taxi" \
-v $(pwd):/var/lib/postgresql/data \
-p 5432:5432 \
postgres:16;

3) Создаем окружение:
apt install python3.12-venv
python3 -m venv .venv
source .venv/bin/activate

4) Устанавливаем pgcli на хосте 
pip install pgcli 

5) Установить libpq
apt install libpq-dev

6) Устанавливаем psycopg2:
pip install psycopg2-binary

7) Подключаемся к БД
pgcli -h localhost -p 5432 -U root -d ny_taxi

8) Установить jupyter notebook
pip install jupyter

9) Переходим в jupyter notebook 
data.ipynb

10) Чтобы успешно перенести наш DDL в Postgresql, необходимо установить SQLalchemy
pip install python3 && pip install sqlalchemy

11) Запускаем PgAdmin
docker run -it \
-e PGADMIN_DEFAULT_EMAIL="admin@admin.com" \
-e PGADMIN_DEFAULT_PASSWORD="root" \
-p 8080:80 \
dpage/pgadmin4

12) Переходим в браузер, чтобы подлючиться к PgAdmin
localhost:8080
 
13) Создаем сеть для контейнеров
docker network create pg-network

14) Пересоздаем контейнер теперь уже с сетью, чтобы они видели друг друга

### БД
sudo docker run -it \
-e POSTGRES_USER="root" \
-e POSTGRES_PASSWORD="root" \
-e POSTGRES_DB="ny_taxi" \
-v $(pwd):/var/lib/postgresql/data \
--network=pg-network \
--name pg-database \ 
-p 5432:5432 \
postgres:16;

### PgAdmin
docker run -it \
-e PGADMIN_DEFAULT_EMAIL="admin@admin.com" \
-e PGADMIN_DEFAULT_PASSWORD="root" \
-p 8080:80 \
--network=pg-network \
--name pg-admin \
dpage/pgadmin4;

15) Заходим в PgAdmin и вводим название контейнера для подключени к базе данных(pg-database)
localhost:8080

16) Конвертируем наш ноутбук в скрипт: 
jupyter nbconvert --to=script data.ipynb

17) При помощи библиотеки argparse мы получили исполняемый скрипт ingest_data.py, который создаст нашу таблицу(В дальнейшем стоит перенести все в Airflow)

python ingest_data.py \
--user=root \ 
--password=root \ 
--host=localhost \
--port=5432 \
--dn_name=ny_taxi \
--table_name=yellow_taxi_trips \
--url={URL}
 
 18) Далее изменим наш Dockerfile, чтобы можно было собрать наш контейнер, после чего можно будет собрать его
docker build -t test:data .

docker run -it test:data \
--user=root \
--password=root \
--host=localhost \
--port=5432 \
--db=ny_taxi \
--table_name=taxi_zone \
--url=https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv

19) Установим docker-compose 
apt install docker-compose

20) Создадим docker-compose.yaml, чтобы положить туда наши контейнеры
Теперь не нужно создавать сеть для них и они увидят друг друга. Запускаем docker-compose 
docker-compose up

 








