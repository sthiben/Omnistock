# Inventarios Analytics Cloud en AWS

Este proyecto implementa una aplicación web en Python/Flask para gestión de inventarios y una arquitectura analítica básica para AWS.

## Objetivo

Diseñar una solución que permita:

1. Registrar productos y movimientos de inventario.
2. Almacenar los datos en una base de datos transaccional.
3. Exportar datos para analítica.
4. Cargar archivos analíticos a Amazon S3.
5. Consultar los datos con Amazon Athena.
6. Visualizar indicadores en Amazon QuickSight.

## Arquitectura propuesta

```text
Aplicación Flask
      ↓
Amazon RDS MySQL
      ↓
Exportación CSV
      ↓
Amazon S3
      ↓
AWS Glue / Athena
      ↓
Amazon QuickSight
```

## Estructura del proyecto

```text
inventarios_analytics_aws/
│
├── app.py
├── config.py
├── database.py
├── etl_export.py
├── s3_upload.py
├── seed_data.py
├── requirements.txt
├── .env.example
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── productos.html
│   ├── nuevo_producto.html
│   ├── movimientos.html
│   └── dashboard.html
│
├── static/
│   └── styles.css
│
└── athena/
    ├── create_table_athena.sql
    └── analytics_queries.sql
```

## Instalación local

Crear entorno virtual:

```bash
python3 -m venv venv
source venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Crear archivo `.env`:

```bash
cp .env.example .env
```

Para pruebas locales puede usar SQLite:

```env
DATABASE_URL=sqlite:///inventarios.db
```

Inicializar datos de prueba:

```bash
python seed_data.py
```

Ejecutar la aplicación:

```bash
python app.py
```

Abrir en el navegador:

```text
http://localhost:5000
```

## Despliegue sugerido en AWS EC2

1. Crear una instancia EC2 con Amazon Linux 2023 o Ubuntu.
2. Abrir el puerto 5000 en el Security Group solo para pruebas.
3. Instalar Python, Git y dependencias.
4. Clonar el proyecto.
5. Crear el archivo `.env`.
6. Ejecutar la aplicación con:

```bash
python app.py
```

Para producción se recomienda usar Gunicorn y Nginx.

## Configuración con Amazon RDS MySQL

En el archivo `.env` usar una URL como:

```env
DATABASE_URL=mysql+pymysql://admin:TU_PASSWORD@endpoint-rds.amazonaws.com:3306/inventarios
```

Antes de conectar desde EC2:

- Verificar que RDS y EC2 estén en la misma VPC.
- Permitir acceso al puerto 3306 desde el Security Group de EC2.
- Crear la base de datos `inventarios`.

## Exportar datos para analítica

```bash
python etl_export.py
```

Esto genera:

```text
exports/inventario_analytics.csv
```

## Subir datos a Amazon S3

Configurar en `.env`:

```env
AWS_REGION=us-east-1
S3_BUCKET=nombre-de-tu-bucket
S3_PREFIX=inventarios/analytics/
```

Luego ejecutar:

```bash
python s3_upload.py
```

## Consultas con Amazon Athena

En la carpeta `athena/` se incluyen scripts SQL para:

- Crear tabla externa sobre archivos CSV en S3.
- Consultar ventas por categoría.
- Consultar productos con bajo stock.
- Calcular valor total del inventario.

## Indicadores para QuickSight

El dashboard puede incluir:

- Total de productos.
- Valor total del inventario.
- Productos con bajo stock.
- Movimientos de entrada y salida.
- Ventas o salidas por categoría.
- Productos con mayor rotación.
