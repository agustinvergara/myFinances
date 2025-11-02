-- Usar la base de datos
USE myfinances_db;

-- Insertar Ingresos de ejemplo
INSERT INTO incomes (source, amount, date, created_at, updated_at) VALUES
('Salario Mensual', 3500.00, '2024-05-01', NOW(), NOW()),
('Venta de item online', 150.50, '2024-05-10', NOW(), NOW()),
('Freelance Diseño Web', 800.00, '2024-05-15', NOW(), NOW());

-- Insertar Gastos de ejemplo
INSERT INTO expenses (description, amount, category, date, created_at, updated_at) VALUES
('Alquiler Mayo', 1200.00, 'Vivienda', '2024-05-05', NOW(), NOW()),
('Supermercado', 250.75, 'Comida', '2024-05-08', NOW(), NOW()),
('Transporte Público', 50.00, 'Transporte', '2024-05-12', NOW(), NOW()),
('Cena con amigos', 85.20, 'Ocio', '2024-05-18', NOW(), NOW()),
('Factura de Internet', 60.00, 'Servicios', '2024-05-20', NOW(), NOW());

-- Insertar Deudas de ejemplo
INSERT INTO debts (name, total_amount, paid_amount, monthly_payment, created_at, updated_at) VALUES
('Préstamo Coche', 15000.00, 2500.00, 350.00, NOW(), NOW()),
('Tarjeta de Crédito', 2000.00, 500.00, 100.00, NOW(), NOW());

-- Insertar Metas de Ahorro de ejemplo
INSERT INTO savings_goals (name, target_amount, current_amount, created_at, updated_at) VALUES
('Fondo de Emergencia', 5000.00, 1500.00, NOW(), NOW()),
('Viaje a Japón', 8000.00, 2200.00, NOW(), NOW());
