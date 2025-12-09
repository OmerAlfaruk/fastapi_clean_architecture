### To Activate Python Vertual env

```
.venv/Scripts/Activate.ps1

```

### To Run Postgres DB in doocker

1. Run Postgres DB container
```bash
docker compose -f docker-compose-dev.yml --env-file .env up -d
```

### Alembic commands
1. initialize alembic
``` bash
alembic init alembic 
```

2. create migration

``` bash
alembic revision --autogenerate -m "your message"

```

3. update database

``` bash
alembic upgrade head

```
4. this will undo the last migration

``` bash
alembic downgrade -1

```

5. this will all migration history

```bash
alembic history --verbose
```





