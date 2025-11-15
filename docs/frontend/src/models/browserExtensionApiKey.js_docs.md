# Documentation: frontend/src/models/browserExtensionApiKey.js

## File Metadata

- **Path**: `frontend/src/models/browserExtensionApiKey.js`
- **Size**: 1100 characters, 43 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import { API_BASE } from "@/utils/constants";
import { baseHeaders } from "@/utils/request";

const BrowserExtensionApiKey = {
  getAll: async () => {
    return await fetch(`${API_BASE}/browser-extension/api-keys`, {
      method: "GET",
      headers: baseHeaders(),
    })
      .then((res) => res.json())
      .catch((e) => {
        console.error(e);
        return { success: false, error: e.message, apiKeys: [] };
      });
  },

  generateKey: async () => {
    return await fetch(`${API_BASE}/browser-extension/api-keys/new`, {
      method: "POST",
      headers: baseHeaders(),
    })
      .then((res) => res.json())
      .catch((e) => {
        console.error(e);
        return { success: false, error: e.message };
      });
  },

  revoke: async (id) => {
    return await fetch(`${API_BASE}/browser-extension/api-keys/${id}`, {
      method: "DELETE",
      headers: baseHeaders(),
    })
      .then((res) => res.json())
      .catch((e) => {
        console.error(e);
        return { success: false, error: e.message };
      });
  },
};

export default BrowserExtensionApiKey;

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

- Test file: `frontend/src/models/browserExtensionApiKey.js`
- Test file: `frontend/src/models/browserExtensionApiKey.js`
- Test file: `frontend/src/models/browserExtensionApiKey.js`