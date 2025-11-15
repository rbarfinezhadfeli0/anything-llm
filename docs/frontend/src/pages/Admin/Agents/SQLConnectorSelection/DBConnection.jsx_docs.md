# Documentation: frontend/src/pages/Admin/Agents/SQLConnectorSelection/DBConnection.jsx

## File Metadata

- **Path**: `frontend/src/pages/Admin/Agents/SQLConnectorSelection/DBConnection.jsx`
- **Size**: 1324 characters, 47 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import PostgreSQLLogo from "./icons/postgresql.png";
import MySQLLogo from "./icons/mysql.png";
import MSSQLLogo from "./icons/mssql.png";
import { X } from "@phosphor-icons/react";

export const DB_LOGOS = {
  postgresql: PostgreSQLLogo,
  mysql: MySQLLogo,
  "sql-server": MSSQLLogo,
};

export default function DBConnection({ connection, onRemove }) {
  const { database_id, engine } = connection;
  function removeConfirmation() {
    if (
      !window.confirm(
        `Delete ${database_id} from the list of available SQL connections? This cannot be undone.`
      )
    )
      return false;
    onRemove(database_id);
  }

  return (
    <div className="flex gap-x-4 items-center">
      <img
        src={DB_LOGOS?.[engine] ?? null}
        alt={`${engine} logo`}
        className="w-10 h-10 rounded-md"
      />
      <div className="flex w-full items-center justify-between">
        <div className="flex flex-col">
          <div className="text-sm font-semibold text-white">{database_id}</div>
          <div className="mt-1 text-xs text-description">{engine}</div>
        </div>
        <button
          type="button"
          onClick={removeConfirmation}
          className="border-none text-white hover:text-red-500"
        >
          <X size={24} />
        </button>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 4 import statements
**Exports**: 2 export statements

## Detailed Walkthrough

### Function: `DBConnection`
Defined at character position 305

### Function: `removeConfirmation`
Defined at character position 403


## Examples and Usage

**Exported members**: DB_LOGOS, DBConnection

Example usage:
```javascript
import { DB_LOGOS } from './DBConnection';
// Use DB_LOGOS here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `./icons/postgresql.png`
- `./icons/mysql.png`
- `./icons/mssql.png`
- `@phosphor-icons/react`

## Tests and Validation

- Test file: `frontend/src/pages/Admin/Agents/SQLConnectorSelection/DBConnection.jsx`
- Test file: `frontend/src/pages/Admin/Agents/SQLConnectorSelection/DBConnection.jsx`