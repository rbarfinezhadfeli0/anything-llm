# Documentation: server/prisma/migrations/20240206181106_init/migration.sql

## File Metadata

- **Path**: `server/prisma/migrations/20240206181106_init/migration.sql`
- **Size**: 621 characters, 14 lines
- **Extension**: `.sql`
- **Type**: Text file

## Original Source

```sql
-- CreateTable
CREATE TABLE "workspace_suggested_messages" (
    "id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "workspaceId" INTEGER NOT NULL,
    "heading" TEXT NOT NULL,
    "message" TEXT NOT NULL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "lastUpdatedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "workspace_suggested_messages_workspaceId_fkey" FOREIGN KEY ("workspaceId") REFERENCES "workspaces" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateIndex
CREATE INDEX "workspace_suggested_messages_workspaceId_idx" ON "workspace_suggested_messages"("workspaceId");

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

- Test file: `server/prisma/migrations/20240206181106_init/migration.sql`
- Test file: `server/prisma/migrations/20240206181106_init/migration.sql`
- Test file: `server/prisma/migrations/20240206181106_init/migration.sql`
- Test file: `server/prisma/migrations/20240206181106_init/migration.sql`