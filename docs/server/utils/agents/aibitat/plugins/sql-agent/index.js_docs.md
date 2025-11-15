# Documentation: server/utils/agents/aibitat/plugins/sql-agent/index.js

## File Metadata

- **Path**: `server/utils/agents/aibitat/plugins/sql-agent/index.js`
- **Size**: 462 characters, 22 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const { SqlAgentGetTableSchema } = require("./get-table-schema");
const { SqlAgentListDatabase } = require("./list-database");
const { SqlAgentListTables } = require("./list-table");
const { SqlAgentQuery } = require("./query");

const sqlAgent = {
  name: "sql-agent",
  startupConfig: {
    params: {},
  },
  plugin: [
    SqlAgentListDatabase,
    SqlAgentListTables,
    SqlAgentGetTableSchema,
    SqlAgentQuery,
  ],
};

module.exports = {
  sqlAgent,
};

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

- Test file: `server/utils/agents/aibitat/plugins/sql-agent/index.js`
- Test file: `server/utils/agents/aibitat/plugins/sql-agent/index.js`
- Test file: `server/utils/agents/aibitat/plugins/sql-agent/index.js`