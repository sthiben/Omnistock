# Proyecto: Conexión entre EC2, RDS y Aplicación Flask en AWS Academy

## Descripción

Este proyecto muestra cómo crear una arquitectura básica en AWS Academy utilizando:

- Amazon EC2
- Amazon RDS (MySQL)
- Amazon S3
- Flask + Python

El objetivo es desplegar una aplicación web que permita realizar operaciones CRUD sobre una base de datos de inventarios alojada en la nube.

---

# Arquitectura General

```text
Usuario Web
     │
     ▼
Instancia EC2 (Flask)
     │
     ├──► Amazon RDS (MySQL)
     │
     └──► Amazon S3 (Archivos)
```

---

# Parte 1 — Creación de la Base de Datos en AWS RDS

## Paso 1. Ingresar a AWS Console

Entrar a AWS Academy y abrir:

```text
AWS Console
```

Buscar el servicio:

```text
RDS
```

---

## Paso 2. Crear Base de Datos

Seleccionar:

```text
Create Database
```

---

## Paso 3. Configuración Básica

### Método de creación

```text
Standard create
```

### Motor

```text
MySQL
```

### Plantilla

```text
Free tier
```

---

## Paso 4. Configuración de Credenciales

Ejemplo:

```text
DB instance identifier:
inventarios-db

Master username:
admin

Master password:
********
```

Guardar estas credenciales.

---

## Paso 5. Configuración de Conectividad

### Public Access

```text
Yes
```

(Solo para pruebas académicas)

### VPC

Usar la misma VPC de la instancia EC2.

---

## Paso 6. Security Group

Permitir el puerto:

```text
3306
```

Tipo:

```text
MYSQL/Aurora
```

Origen:

- Security Group EC2
o
- IP privada EC2

---

## Paso 7. Obtener Endpoint RDS

Ir a:

```text
RDS → Databases → Connectivity & security
```

Copiar:

```text
Endpoint
```

Ejemplo:

```text
inventarios-db.abc123.us-east-1.rds.amazonaws.com
```

---

# Parte 2 — Configuración desde la Instancia EC2

## Paso 1. Crear EC2

Ir a:

```text
EC2 → Launch Instance
```

Seleccionar:

- Amazon Linux 2023
- t2.micro

---

## Paso 2. Security Group EC2

Permitir:

| Servicio | Puerto |
|---|---|
| SSH | 22 |
| HTTP | 80 |
| Flask | 5000 |

---

## Paso 3. Conectarse por SSH

Desde terminal:

```bash
ssh -i clave.pem ec2-user@IP_PUBLICA
```

---

## Paso 4. Actualizar el Sistema

Amazon Linux 2023 usa `dnf`.

```bash
sudo dnf update -y
```

---

## Paso 5. Instalar Cliente MySQL

```bash
sudo dnf install mariadb105 -y
```

Verificar:

```bash
mysql --version
```

---

## Paso 6. Conectarse a RDS

```bash
mysql -h ENDPOINT_RDS -u admin -p
```

Ejemplo:

```bash
mysql -h inventarios-db.abc123.us-east-1.rds.amazonaws.com -u admin -p
```

---

## Paso 7. Crear Base de Datos

Dentro de MySQL:

```sql
CREATE DATABASE inventarios;
SHOW DATABASES;
```

Seleccionar la base:

```sql
USE inventarios;
```

---

# Parte 3 — Configuración del Entorno Python

## Paso 1. Instalar Python y pip

```bash
sudo dnf install python3 python3-pip -y
```

---

## Paso 2. Crear Entorno Virtual

```bash
python3 -m venv venv
```

Activar:

```bash
source venv/bin/activate
```

---

## Paso 3. Instalar Dependencias

```bash
pip install flask pymysql
```

---

# Parte 4 — Script Flask para CRUD

## Archivo: `app.py`

El script realiza:

- Conexión a RDS
- Creación automática de la base de datos
- Creación de tablas
- CRUD de productos
- Inserción de 10 productos iniciales

---

## Variables de Configuración

```python
DB_HOST = "ENDPOINT_RDS"
DB_USER = "admin"
DB_PASSWORD = "PASSWORD"
DB_NAME = "inventarios"
```

---

## Función de Conexión

```python
def get_connection(with_db=True):
    config = {
        "host": DB_HOST,
        "user": DB_USER,
        "password": DB_PASSWORD,
        "cursorclass": pymysql.cursors.DictCursor
    }

    if with_db:
        config["database"] = DB_NAME

    return pymysql.connect(**config)
```

---

## Crear Base de Datos

```python
def crear_base_datos():
    conexion = get_connection(with_db=False)

    with conexion.cursor() as cursor:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")

    conexion.commit()
    conexion.close()
```

---

## Crear Tabla Productos

```python
def crear_tabla():
    conexion = get_connection()

    with conexion.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100),
                categoria VARCHAR(100),
                cantidad INT,
                precio DECIMAL(10,2)
            )
        """)

    conexion.commit()
    conexion.close()
```

---

# Parte 5 — Ejecutar la Aplicación

## Ejecutar Flask

```bash
python app.py
```

---

## Acceder desde Navegador

```text
http://IP_PUBLICA_EC2:5000
```

---

# Parte 6 — Configurar Security Group para Flask

En EC2:

```text
Security Groups → Inbound Rules
```

Agregar:

| Tipo | Puerto |
|---|---|
| Custom TCP | 5000 |

Origen:

```text
0.0.0.0/0
```

(Solo para pruebas)

---

# Parte 7 — Integración con Amazon S3

## Crear Bucket

Ir a:

```text
S3 → Create Bucket
```

Ejemplo:

```text
inventarios-imagenes
```

---

## Instalar AWS CLI

```bash
sudo dnf install awscli -y
```

---

## Crear Rol IAM para EC2

Agregar política:

```text
AmazonS3FullAccess
```

Asociar el rol a la EC2.

---

## Probar conexión a S3

```bash
aws s3 ls
```

---

## Subir Archivo

```bash
aws s3 cp imagen.png s3://inventarios-imagenes/
```

---

# Problemas Comunes

## Error: Unknown database 'inventarios'

Significa que la base de datos no existe.

Solución:

```sql
CREATE DATABASE inventarios;
```

---

## Error: Can't connect to MySQL server

Verificar:

- Security Group RDS
- Puerto 3306
- Endpoint correcto
- VPC correcta

---

## Error: Access denied

Verificar:

- Usuario
- Contraseña
- Permisos del usuario MySQL

---

# Resultado Final

La arquitectura permite:

✅ Crear productos  
✅ Editar productos  
✅ Eliminar productos  
✅ Conectar Flask con RDS  
✅ Integrar almacenamiento S3  
✅ Ejecutar aplicaciones web en AWS  
