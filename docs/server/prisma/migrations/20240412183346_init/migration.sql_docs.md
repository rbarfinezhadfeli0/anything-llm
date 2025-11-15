# Documentation: server/prisma/migrations/20240412183346_init/migration.sql

## File Metadata

- **Path**: `server/prisma/migrations/20240412183346_init/migration.sql`
- **Size**: 1085 characters, 25 lines
- **Extension**: `.sql`
- **Type**: Text file

## Original Source

```sql
-- AlterTable
ALTER TABLE "workspaces" ADD COLUMN "agentModel" TEXT;
ALTER TABLE "workspaces" ADD COLUMN "agentProvider" TEXT;

-- CreateTable
CREATE TABLE "workspace_agent_invocations" (
    "id" INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    "uuid" TEXT NOT NULL,
    "prompt" TEXT NOT NULL,
    "closed" BOOLEAN NOT NULL DEFAULT false,
    "user_id" INTEGER,
    "thread_id" INTEGER,
    "workspace_id" INTEGER NOT NULL,
    "createdAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "lastUpdatedAt" DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "workspace_agent_invocations_user_id_fkey" FOREIGN KEY ("user_id") REFERENCES "users" ("id") ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT "workspace_agent_invocations_workspace_id_fkey" FOREIGN KEY ("workspace_id") REFERENCES "workspaces" ("id") ON DELETE CASCADE ON UPDATE CASCADE
);

-- CreateIndex
CREATE UNIQUE INDEX "workspace_agent_invocations_uuid_key" ON "workspace_agent_invocations"("uuid");

-- CreateIndex
CREATE INDEX "workspace_agent_invocations_uuid_idx" ON "workspace_agent_invocations"("uuid");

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

- Test file: `server/prisma/migrations/20240412183346_init/migration.sql`
- Test file: `server/prisma/migrations/20240412183346_init/migration.sql`
- Test file: `server/prisma/migrations/20240412183346_init/migration.sql`
- Test file: `server/prisma/migrations/20240412183346_init/migration.sql`