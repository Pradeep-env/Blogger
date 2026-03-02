-- 1. Users Table (Core Auth)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(60) NOT NULL,
    email VARCHAR(60) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Profile Table (Settings & Encrypted API Keys)
CREATE TABLE profile (
    user_id UUID PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
    dob DATE,
    gender VARCHAR(10),
    topics JSONB,
    slack_webhook_url TEXT, 
    ai_api TEXT, 
    google_search_api TEXT,
    hashnode_api TEXT,
    substack_api TEXT
);

-- 3. Trends Table (The Global "Trend Hunter" Cache)
CREATE TABLE trends (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    search_volume INTEGER,
    growth_per INTEGER,
    source_metadata JSONB,
    discovered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. Drafts Table (The AI Workspace)
CREATE TABLE drafts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    trend_id UUID REFERENCES trends(id), 
    title TEXT,
    content_json JSONB,
    status VARCHAR(20) DEFAULT 'draft',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 5. Publish Logs (Distribution Tracking)
CREATE TABLE publish_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    draft_id UUID REFERENCES drafts(id),
    platform VARCHAR(20),
    status VARCHAR(20) DEFAULT 'pending',
    external_url TEXT,
    published_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
