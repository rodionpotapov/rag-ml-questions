CREATE TABLE IF NOT EXISTS rag_logs
(
    timestamp DateTime,
    question String,
    answer String,
    sources String,
    latency_ms UInt32,
    status String,
    error String
) 
ENGINE = MergeTree
ORDER BY timestamp;
