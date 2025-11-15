# Documentation: server/prisma/migrations/20250506214129_init/migration.sql

## File Metadata

- **Path**: `server/prisma/migrations/20250506214129_init/migration.sql`
- **Size**: 636 characters, 14 lines
- **Extension**: `.sql`
- **Type**: Text file

## Original Source

```sql
-- CreateTable
CREATE TABLE "prompt_history" (
    "id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "workspaceId" INTEGER NOT NULL,
    "prompt" TEXT NOT NULL,
    "modifiedBy" INTEGER,
    "modifiedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "prompt_history_workspaceId_fkey" FOREIGN KEY ("workspaceId") REFERENCES "workspaces" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "prompt_history_modifiedBy_fkey" FOREIGN KEY ("modifiedBy") REFERENCES "users" ("id") ON DELETE SET NULL ON UPDATE CASCADE
);

-- CreateIndex
CREATE INDEX "prompt_history_workspaceId_idx" ON "prompt_history"("workspaceId");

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

- Test file: `server/prisma/migrations/20250506214129_init/migration.sql`
- Test file: `server/prisma/migrations/20250506214129_init/migration.sql`
- Test file: `server/prisma/migrations/20250506214129_init/migration.sql`
- Test file: `server/prisma/migrations/20250506214129_init/migration.sql`