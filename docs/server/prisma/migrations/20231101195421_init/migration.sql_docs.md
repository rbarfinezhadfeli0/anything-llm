# Documentation: server/prisma/migrations/20231101195421_init/migration.sql

## File Metadata

- **Path**: `server/prisma/migrations/20231101195421_init/migration.sql`
- **Size**: 344 characters, 12 lines
- **Extension**: `.sql`
- **Type**: Text file

## Original Source

```sql
-- CreateTable
CREATE TABLE "cache_data" (
    "id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "name" TEXT NOT NULL,
    "data" TEXT NOT NULL,
    "belongsTo" TEXT,
    "byId" INTEGER,
    "expiresAt" DATETIME,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "lastUpdatedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

```

## High-Level Overview

**Purpose**: SQL file

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/prisma/migrations/20231101195421_init/migration.sql`
- Test file: `server/prisma/migrations/20231101195421_init/migration.sql`
- Test file: `server/prisma/migrations/20231101195421_init/migration.sql`
- Test file: `server/prisma/migrations/20231101195421_init/migration.sql`