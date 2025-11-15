# Documentation: server/prisma/migrations/20240824005054_init/migration.sql

## File Metadata

- **Path**: `server/prisma/migrations/20240824005054_init/migration.sql`
- **Size**: 633 characters, 16 lines
- **Extension**: `.sql`
- **Type**: Text file

## Original Source

```sql
-- CreateTable
CREATE TABLE "browser_extension_api_keys" (
    "id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "key" TEXT NOT NULL,
    "user_id" INTEGER,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "lastUpdatedAt" DATETIME NOT NULL,
    CONSTRAINT "browser_extension_api_keys_user_id_fkey" FOREIGN KEY ("user_id") REFERENCES "users" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateIndex
CREATE UNIQUE INDEX "browser_extension_api_keys_key_key" ON "browser_extension_api_keys"("key");

-- CreateIndex
CREATE INDEX "browser_extension_api_keys_user_id_idx" ON "browser_extension_api_keys"("user_id");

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

- Test file: `server/prisma/migrations/20240824005054_init/migration.sql`
- Test file: `server/prisma/migrations/20240824005054_init/migration.sql`
- Test file: `server/prisma/migrations/20240824005054_init/migration.sql`
- Test file: `server/prisma/migrations/20240824005054_init/migration.sql`