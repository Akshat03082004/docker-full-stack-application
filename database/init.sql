CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
);

INSERT INTO users(name,email)
VALUES
('Akshat Sharma','akshat@example.com'),
('John Doe','john@example.com'),
('Alice Smith','alice@example.com');