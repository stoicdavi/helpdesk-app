CREATE TABLE tickets (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    status VARCHAR(20) NOT NULL DEFAULT 'open'
        CHECK (status IN ('open', 'in_progress', 'closed')),
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_by VARCHAR(100) NOT NULL
);

INSERT INTO tickets (title, description, created_by) VALUES
    ('Cannot connect to VPN', 'VPN client times out on login', 'Alice Wanjiru'),
    ('Printer offline', 'Office printer not responding', 'Brian Otieno');

