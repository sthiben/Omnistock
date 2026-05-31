-- Valor total del inventario
SELECT SUM(valor_inventario) AS valor_total_inventario
FROM inventario_analytics;

-- Productos con bajo stock
SELECT DISTINCT nombre, categoria, stock, stock_minimo
FROM inventario_analytics
WHERE stock <= stock_minimo;

-- Movimientos por categoría
SELECT categoria, tipo, SUM(cantidad) AS total_unidades
FROM inventario_analytics
GROUP BY categoria, tipo
ORDER BY categoria;

-- Productos con mayor salida
SELECT nombre, SUM(cantidad) AS total_salidas
FROM inventario_analytics
WHERE tipo = 'salida'
GROUP BY nombre
ORDER BY total_salidas DESC;

-- Valor de movimientos por categoría
SELECT categoria, SUM(valor_movimiento) AS valor_movimientos
FROM inventario_analytics
GROUP BY categoria
ORDER BY valor_movimientos DESC;
