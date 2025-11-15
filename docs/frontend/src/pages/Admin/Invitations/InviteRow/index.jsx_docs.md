# Documentation: frontend/src/pages/Admin/Invitations/InviteRow/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/Admin/Invitations/InviteRow/index.jsx`
- **Size**: 2561 characters, 80 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useEffect, useRef, useState } from "react";
import { titleCase } from "text-case";
import Admin from "@/models/admin";
import { Trash } from "@phosphor-icons/react";

export default function InviteRow({ invite }) {
  const rowRef = useRef(null);
  const [status, setStatus] = useState(invite.status);
  const [copied, setCopied] = useState(false);
  const handleDelete = async () => {
    if (
      !window.confirm(
        `Are you sure you want to deactivate this invite?\nAfter you do this it will not longer be useable.\n\nThis action is irreversible.`
      )
    )
      return false;
    if (rowRef?.current) {
      rowRef.current.children[0].innerText = "Disabled";
    }
    setStatus("disabled");
    await Admin.disableInvite(invite.id);
  };
  const copyInviteLink = () => {
    if (!invite) return false;
    window.navigator.clipboard.writeText(
      `${window.location.origin}/accept-invite/${invite.code}`
    );
    setCopied(true);
  };

  useEffect(() => {
    function resetStatus() {
      if (!copied) return false;
      setTimeout(() => {
        setCopied(false);
      }, 3000);
    }
    resetStatus();
  }, [copied]);

  return (
    <>
      <tr
        ref={rowRef}
        className="bg-transparent text-white text-opacity-80 text-xs font-medium border-b border-white/10 h-10"
      >
        <td scope="row" className="px-6 whitespace-nowrap">
          {titleCase(status)}
        </td>
        <td className="px-6">
          {invite.claimedBy
            ? invite.claimedBy?.username || "deleted user"
            : "--"}
        </td>
        <td className="px-6">{invite.createdBy?.username || "deleted user"}</td>
        <td className="px-6">{invite.createdAt}</td>
        <td className="px-6 flex items-center gap-x-6 h-full mt-1">
          {status === "pending" && (
            <>
              <button
                onClick={copyInviteLink}
                disabled={copied}
                className="text-xs font-medium text-blue-300 rounded-lg hover:text-blue-400 hover:underline"
              >
                {copied ? "Copied" : "Copy Invite Link"}
              </button>
              <button
                onClick={handleDelete}
                className="text-xs font-medium text-white/80 light:text-black/80 hover:light:text-red-500 hover:text-red-300 rounded-lg px-2 py-1 hover:bg-white hover:light:bg-red-50 hover:bg-opacity-10"
              >
                <Trash className="h-5 w-5" />
              </button>
            </>
          )}
        </td>
      </tr>
    </>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 4 import statements
**Exports**: 1 export statements
**Functions**: 2 function(s) defined

## Detailed Walkthrough

### Function: `InviteRow`
Defined at character position 191

### Function: `handleDelete`
Defined at character position 359

### Function: `copyInviteLink`
Defined at character position 767

### Function: `resetStatus`
Defined at character position 992


## Examples and Usage

**Exported members**: InviteRow

Example usage:
```javascript
import { InviteRow } from './index';
// Use InviteRow here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `text-case`
- `@/models/admin`
- `@phosphor-icons/react`

## Tests and Validation

- Test file: `frontend/src/pages/Admin/Invitations/InviteRow/index.jsx`
- Test file: `frontend/src/pages/Admin/Invitations/InviteRow/index.jsx`