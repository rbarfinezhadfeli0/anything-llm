# Documentation: docker/docker-compose.yml

## File Metadata

- **Path**: `docker/docker-compose.yml`
- **Size**: 690 characters, 32 lines
- **Extension**: `.yml`
- **Type**: Text file

## Original Source

```yml
name: anythingllm

networks:
  anything-llm:
    driver: bridge

services:
  anything-llm:
    container_name: anythingllm
    build:
      context: ../.
      dockerfile: ./docker/Dockerfile
      args:
        ARG_UID: ${UID:-1000}
        ARG_GID: ${GID:-1000}
    cap_add:
      - SYS_ADMIN
    volumes:
      - "./.env:/app/server/.env"
      - "../server/storage:/app/server/storage"
      - "../collector/hotdir/:/app/collector/hotdir"
      - "../collector/outputs/:/app/collector/outputs"
    user: "${UID:-1000}:${GID:-1000}"
    ports:
      - "3001:3001"
    env_file:
      - .env
    networks:
      - anything-llm
    extra_hosts:
      - "host.docker.internal:host-gateway"

```

## High-Level Overview

**Purpose**: Configuration file

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `docker/docker-compose.yml`
- Test file: `docker/docker-compose.yml`
- Test file: `docker/docker-compose.yml`
- Test file: `docker/docker-compose.yml`