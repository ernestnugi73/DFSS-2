# Distributed File Storage System (DFSS)

A scalable, fault-tolerant distributed file storage system that distributes files across multiple storage nodes with automatic replication.

## Features

- **File Chunking**: Automatic splitting of large files into manageable chunks
- **Replication**: Configurable replication factor (default: 3 replicas per chunk)
- **Fault Tolerance**: System continues operating even when nodes fail
- **Metadata Management**: Centralized tracking of file locations
- **Load Balancing**: Even distribution of chunks across available nodes
- **Heartbeat Monitoring**: Automatic detection of failed nodes

## Architecture

The system consists of three main components:

1. **Metadata Server**: Tracks file metadata, chunk locations, and node health
2. **Storage Nodes**: Store file chunks and serve read/write requests
3. **Client**: Provides CLI interface for file operations

## Quick Start

### Prerequisites

- Python 3.8+
- pip

### Local Development Setup

1. **Clone and setup environment**
   ```bash
   git clone <repository-url>
   cd distributed-file-system
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   