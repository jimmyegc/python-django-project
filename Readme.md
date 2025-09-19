
### Django, Curso de Django para Principiantes

https://www.youtube.com/watch?v=T1intZyhXDU

Instalar entorno virtual
```
virtualenv venv
```

Instalación Django
```
pip install django
```

Creación del proyecto
```
django-admin startproject mysite .
```

Ejecutar servidor
```
python manage.py runserver 3000
```

Comenzar una aplicación
```
python manage.py startapp blog
```

Migraciones (Creación de Tablas)

```
python manage.py makemigrations
python manage.py migrate
```

Shell
```
python manage.py shell
```

Admin superuser

```
python manage.py createsuperuser
```