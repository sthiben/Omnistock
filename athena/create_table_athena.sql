-- Cambiar el nombre del bucket y la ruta S3 antes de ejecutar.

CREATE EXTERNAL TABLE IF NOT EXISTS inventario_analytics (
    producto_id INT,
    nombre STRING,
    categoria STRING,
    proveedor STRING,
    stock INT,
    stock_minimo INT,
    precio DOUBLE,
    tipo STRING,
    cantidad INT,
    fecha STRING,
    observacion STRING,
    valor_movimiento DOUBLE,
    valor_inventario DOUBLE,
    estado_stock STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
    "separatorChar" = ",",
    "quoteChar" = "\""
)
LOCATION 's3://NOMBRE-DE-TU-BUCKET/inventarios/analytics/'
TBLPROPERTIES (
    "skip.header.line.count" = "1"
);
