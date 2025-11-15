# Documentation: server/utils/prisma/index.js

## File Metadata

- **Path**: `server/utils/prisma/index.js`
- **Size**: 389 characters, 14 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const { PrismaClient } = require("@prisma/client");

// npx prisma introspect
// npx prisma generate
// npx prisma migrate dev --name init -> ensures that db is in sync with schema
// npx prisma migrate reset -> resets the db

const logLevels = ["error", "info", "warn"]; // add "query" to debug query logs
const prisma = new PrismaClient({
  log: logLevels,
});

module.exports = prisma;

```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/prisma/index.js`
- Test file: `server/utils/prisma/index.js`
- Test file: `server/utils/prisma/index.js`