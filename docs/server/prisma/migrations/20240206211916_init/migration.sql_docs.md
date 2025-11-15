# Documentation: server/prisma/migrations/20240206211916_init/migration.sql

## File Metadata

- **Path**: `server/prisma/migrations/20240206211916_init/migration.sql`
- **Size**: 308 characters, 12 lines
- **Extension**: `.sql`
- **Type**: Text file

## Original Source

```sql
-- CreateTable
CREATE TABLE "event_logs" (
    "id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "event" TEXT NOT NULL,
    "metadata" TEXT,
    "userId" INTEGER,
    "occurredAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- CreateIndex
CREATE INDEX "event_logs_event_idx" ON "event_logs"("event");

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

- Test file: `server/prisma/migrations/20240206211916_init/migration.sql`
- Test file: `server/prisma/migrations/20240206211916_init/migration.sql`
- Test file: `server/prisma/migrations/20240206211916_init/migration.sql`
- Test file: `server/prisma/migrations/20240206211916_init/migration.sql`