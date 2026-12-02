CREATE TABLE IF NOT EXISTS accounts (
    id UUID PRIMARY KEY,
    steamid64 TEXT,
    profile_metadata JSONB NOT NULL DEFAULT '{}',
    associated_instance_id UUID,
    status TEXT NOT NULL,
    last_successful_sync TIMESTAMPTZ,
    data_source JSONB NOT NULL DEFAULT '{}',
    freshness TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS instances (
    id UUID PRIMARY KEY,
    lifecycle_state TEXT NOT NULL,
    os_image TEXT,
    resource_config JSONB NOT NULL DEFAULT '{}',
    network_config JSONB NOT NULL DEFAULT '{}',
    storage_allocation_bytes BIGINT,
    agent_model_version TEXT,
    health_status TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS resource_metrics (
    id UUID PRIMARY KEY,
    instance_id UUID REFERENCES instances(id),
    timestamp TIMESTAMPTZ NOT NULL,
    ram_available_bytes BIGINT,
    cpu_percent DOUBLE PRECISION,
    gpu_percent DOUBLE PRECISION,
    vram_used_bytes BIGINT,
    disk_free_bytes BIGINT,
    network_latency_ms DOUBLE PRECISION
);

CREATE TABLE IF NOT EXISTS matches (
    id UUID PRIMARY KEY,
    map_name TEXT,
    game_mode TEXT,
    match_format TEXT,
    match_id_external TEXT,
    score JSONB NOT NULL DEFAULT '{}',
    result TEXT,
    started_at TIMESTAMPTZ,
    ended_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS audit_logs (
    id UUID PRIMARY KEY,
    timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    actor TEXT,
    action TEXT NOT NULL,
    subject_type TEXT,
    subject_id TEXT,
    details JSONB NOT NULL DEFAULT '{}'
);
