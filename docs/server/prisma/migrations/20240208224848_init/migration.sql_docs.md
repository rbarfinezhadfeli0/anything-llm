# Documentation: server/prisma/migrations/20240208224848_init/migration.sql

## File Metadata

- **Path**: `server/prisma/migrations/20240208224848_init/migration.sql`
- **Size**: 1004 characters, 25 lines
- **Extension**: `.sql`
- **Type**: Text file

## Original Source

```sql
-- AlterTable
ALTER TABLE "workspace_chats" ADD COLUMN "thread_id" INTEGER;

-- CreateTable
CREATE TABLE "workspace_threads" (
    "id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "name" TEXT NOT NULL,
    "slug" TEXT NOT NULL,
    "workspace_id" INTEGER NOT NULL,
    "user_id" INTEGER,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "lastUpdatedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "workspace_threads_workspace_id_fkey" FOREIGN KEY ("workspace_id") REFERENCES "workspaces" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "workspace_threads_user_id_fkey" FOREIGN KEY ("user_id") REFERENCES "users" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateIndex
CREATE UNIQUE INDEX "workspace_threads_slug_key" ON "workspace_threads"("slug");

-- CreateIndex
CREATE INDEX "workspace_threads_workspace_id_idx" ON "workspace_threads"("workspace_id");

-- CreateIndex
CREATE INDEX "workspace_threads_user_id_idx" ON "workspace_threads"("user_id");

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

- Test file: `server/prisma/migrations/20240208224848_init/migration.sql`
- Test file: `server/prisma/migrations/20240208224848_init/migration.sql`
- Test file: `server/prisma/migrations/20240208224848_init/migration.sql`
- Test file: `server/prisma/migrations/20240208224848_init/migration.sql`