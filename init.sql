CREATE TABLE IF NOT EXISTS clients (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    patronymic VARCHAR(50),
    birth_date DATE NOT NULL,
    residence VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Вставка тестовых данных (опционально)
INSERT INTO clients (first_name, last_name, patronymic, birth_date, residence) VALUES
('Иван', 'Иванов', 'Иванович', '1990-05-15', 'Москва'),
('Петр', 'Петров', 'Петрович', '1985-08-22', 'Санкт-Петербург')
ON CONFLICT DO NOTHING;