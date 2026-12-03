CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL
);

CREATE TABLE tickets (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) NOT NULL DEFAULT 'open'
        CHECK (status IN ('open', 'in_progress', 'closed')),
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

INSERT INTO users (name, email) VALUES
    ('Alice Wanjiru', 'alice@example.com'),
    ('Brian Otieno', 'brian@example.com');

INSERT INTO tickets (title, description, user_id) VALUES
    ('Cannot connect to VPN', 'VPN client times out on login', 1),
    ('Printer offline', 'Office printer not responding', 2);

