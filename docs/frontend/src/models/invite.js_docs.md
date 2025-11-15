# Documentation: frontend/src/models/invite.js

## File Metadata

- **Path**: `frontend/src/models/invite.js`
- **Size**: 704 characters, 28 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import { API_BASE } from "@/utils/constants";

const Invite = {
  checkInvite: async (inviteCode) => {
    return await fetch(`${API_BASE}/invite/${inviteCode}`, {
      method: "GET",
    })
      .then((res) => res.json())
      .catch((e) => {
        console.error(e);
        return { invite: null, error: e.message };
      });
  },
  acceptInvite: async (inviteCode, newUserInfo = {}) => {
    return await fetch(`${API_BASE}/invite/${inviteCode}`, {
      method: "POST",
      body: JSON.stringify(newUserInfo),
    })
      .then((res) => res.json())
      .catch((e) => {
        console.error(e);
        return { success: false, error: e.message };
      });
  },
};

export default Invite;

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 1 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/utils/constants`

## Tests and Validation

- Test file: `frontend/src/models/invite.js`
- Test file: `frontend/src/models/invite.js`
- Test file: `frontend/src/models/invite.js`