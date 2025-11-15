# Documentation: frontend/src/pages/WorkspaceSettings/Members/WorkspaceMemberRow/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceSettings/Members/WorkspaceMemberRow/index.jsx`
- **Size**: 449 characters, 16 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { titleCase } from "text-case";

export default function WorkspaceMemberRow({ user }) {
  return (
    <>
      <tr className="bg-transparent text-theme-text-primary text-sm font-medium">
        <th scope="row" className="px-6 py-4 whitespace-nowrap">
          {user.username}
        </th>
        <td className="px-6 py-4">{titleCase(user.role)}</td>
        <td className="px-6 py-4">{user.lastUpdatedAt}</td>
      </tr>
    </>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 1 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `WorkspaceMemberRow`
Defined at character position 55


## Examples and Usage

**Exported members**: WorkspaceMemberRow

Example usage:
```javascript
import { WorkspaceMemberRow } from './index';
// Use WorkspaceMemberRow here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `text-case`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceSettings/Members/WorkspaceMemberRow/index.jsx`
- Test file: `frontend/src/pages/WorkspaceSettings/Members/WorkspaceMemberRow/index.jsx`