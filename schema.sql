-- Users
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hashed_password TEXT NOT NULL,
    role VARCHAR(20) DEFAULT 'user',
    balance INTEGER DEFAULT 0,
    membership_days INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Translation Jobs
CREATE TABLE translation_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id INTEGER REFERENCES users(id),
    bilibili_url TEXT NOT NULL,
    video_url TEXT,
    status VARCHAR(20) DEFAULT 'processing',
    created_at TIMESTAMP DEFAULT NOW()
);

-- Forum Posts
CREATE TABLE forum_posts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    likes INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Comments
CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    post_id INTEGER REFERENCES forum_posts(id),
    user_id INTEGER REFERENCES users(id),
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Payments
CREATE TABLE payment_requests (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id INTEGER REFERENCES users(id),
    amount_vnd INTEGER NOT NULL,
    bank_info TEXT,
    status VARCHAR(20) DEFAULT 'pending',
    verified_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Pricing
CREATE TABLE pricing (
    id SERIAL PRIMARY KEY,
    service_name VARCHAR(100) NOT NULL,
    price_per_minute INTEGER DEFAULT 500,
    description TEXT
);

-- Seed Admin
INSERT INTO users (username, email, hashed_password, role, balance, membership_days)
VALUES ('huyadmin', 'admin@autosub.vn', '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW', 'admin', 999999, 3650);

INSERT INTO pricing (service_name, price_per_minute, description)
VALUES
    ('Dịch phim cơ bản', 500, '500đ mỗi phút video'),
    ('Gói thành viên tháng', 50000, 'Truy cập không giới hạn 30 ngày');
