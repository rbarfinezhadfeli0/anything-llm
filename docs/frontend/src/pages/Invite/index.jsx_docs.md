# Documentation: frontend/src/pages/Invite/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/Invite/index.jsx`
- **Size**: 1522 characters, 57 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { FullScreenLoader } from "@/components/Preloader";
import Invite from "@/models/invite";
import NewUserModal from "./NewUserModal";
import ModalWrapper from "@/components/ModalWrapper";

export default function InvitePage() {
  const { code } = useParams();
  const [result, setResult] = useState({
    status: "loading",
    message: null,
  });

  useEffect(() => {
    async function checkInvite() {
      if (!code) {
        setResult({
          status: "invalid",
          message: "No invite code provided.",
        });
        return;
      }
      const { invite, error } = await Invite.checkInvite(code);
      setResult({
        status: invite ? "valid" : "invalid",
        message: error,
      });
    }
    checkInvite();
  }, []);

  if (result.status === "loading") {
    return (
      <div className="w-screen h-screen overflow-hidden bg-theme-bg-container flex">
        <FullScreenLoader />
      </div>
    );
  }

  if (result.status === "invalid") {
    return (
      <div className="w-screen h-screen overflow-hidden bg-theme-bg-container flex items-center justify-center">
        <p className="text-red-400 text-lg">{result.message}</p>
      </div>
    );
  }

  return (
    <div className="w-screen h-screen overflow-hidden bg-theme-bg-container flex items-center justify-center">
      <ModalWrapper isOpen={true}>
        <NewUserModal />
      </ModalWrapper>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 6 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `InvitePage`
Defined at character position 308

### Function: `checkInvite`
Defined at character position 478


## Examples and Usage

**Exported members**: InvitePage

Example usage:
```javascript
import { InvitePage } from './index';
// Use InvitePage here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `react-router-dom`
- `@/components/Preloader`
- `@/models/invite`
- `./NewUserModal`
- `@/components/ModalWrapper`

## Tests and Validation

- Test file: `frontend/src/pages/Invite/index.jsx`
- Test file: `frontend/src/pages/Invite/index.jsx`