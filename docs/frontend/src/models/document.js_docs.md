# Documentation: frontend/src/models/document.js

## File Metadata

- **Path**: `frontend/src/models/document.js`
- **Size**: 1029 characters, 39 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import { API_BASE } from "@/utils/constants";
import { baseHeaders } from "@/utils/request";

const Document = {
  createFolder: async (name) => {
    return await fetch(`${API_BASE}/document/create-folder`, {
      method: "POST",
      headers: baseHeaders(),
      body: JSON.stringify({ name }),
    })
      .then((res) => res.json())
      .catch((e) => {
        console.error(e);
        return { success: false, error: e.message };
      });
  },
  moveToFolder: async (files, folderName) => {
    const data = {
      files: files.map((file) => ({
        from: file.folderName ? `${file.folderName}/${file.name}` : file.name,
        to: `${folderName}/${file.name}`,
      })),
    };

    return await fetch(`${API_BASE}/document/move-files`, {
      method: "POST",
      headers: baseHeaders(),
      body: JSON.stringify(data),
    })
      .then((res) => res.json())
      .catch((e) => {
        console.error(e);
        return { success: false, error: e.message };
      });
  },
};

export default Document;

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 2 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/utils/constants`
- `@/utils/request`

## Tests and Validation

- Test file: `frontend/src/models/document.js`
- Test file: `frontend/src/models/document.js`
- Test file: `frontend/src/models/document.js`