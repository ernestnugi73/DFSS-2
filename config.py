"""
Enhanced DFSS Configuration with new features
"""

# Chunk Configuration
CHUNK_SIZE = 4 * 1024 * 1024  # 4MB
REPLICATION_FACTOR = 3

# Network Configuration
METADATA_SERVER_HOST = "localhost"
METADATA_SERVER_PORT = 5000
STORAGE_NODE_BASE_PORT = 5001

# Heartbeat Configuration
HEARTBEAT_INTERVAL = 5  # seconds
NODE_TIMEOUT = 15  # seconds (3 missed heartbeats)

# Storage Configuration
STORAGE_BASE_PATH = "./storage"
MAX_STORAGE_PER_NODE = 10 * 1024 * 1024 * 1024  # 10GB

# Retry Configuration
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds

# Enhanced Features Configuration
ENABLE_SEARCH_INDEXING = True
MAX_VERSIONS_PER_FILE = 10
VERSION_RETENTION_DAYS = 30
ENABLE_REAL_TIME_LOGGING = True
METRICS_COLLECTION_INTERVAL = 30  # seconds

# Frontend Configuration
FRONTEND_HOST = "localhost"
FRONTEND_PORT = 8000

# Storage Nodes Configuration
STORAGE_NODES = {
    "node1": "http://localhost:5001",
    "node2": "http://localhost:5002", 
    "node3": "http://localhost:5003"
}

# Search Configuration
SEARCH_RESULTS_LIMIT = 100
ENABLE_FULL_TEXT_SEARCH = True

# Progress Tracking
PROGRESS_UPDATE_INTERVAL = 1  # seconds

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Security
SECRET_KEY = "dfss-enhanced-secret-key-2024"

# Upload Configuration
MAX_UPLOAD_SIZE = 100 * 1024 * 1024  # 100MB
ALLOWED_EXTENSIONS = {
    'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx',
    'xls', 'xlsx', 'ppt', 'pptx', 'zip', 'tar', 'gz'
}