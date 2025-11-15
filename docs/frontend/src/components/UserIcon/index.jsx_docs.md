# Documentation: frontend/src/components/UserIcon/index.jsx

## File Metadata

- **Path**: `frontend/src/components/UserIcon/index.jsx`
- **Size**: 1117 characters, 43 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React, { memo } from "react";
import usePfp from "../../hooks/usePfp";
import UserDefaultPfp from "./user.svg";
import WorkspaceDefaultPfp from "./workspace.svg";

const UserIcon = memo(({ role }) => {
  const { pfp } = usePfp();

  return (
    <div className="relative w-[35px] h-[35px] rounded-full flex-shrink-0 overflow-hidden">
      {role === "user" && <RenderUserPfp pfp={pfp} />}
      {role !== "user" && (
        <img
          src={WorkspaceDefaultPfp}
          alt="system profile picture"
          className="flex items-center justify-center rounded-full border-solid border border-white/40 light:border-theme-sidebar-border light:bg-theme-bg-chat-input"
        />
      )}
    </div>
  );
});

function RenderUserPfp({ pfp }) {
  if (!pfp)
    return (
      <img
        src={UserDefaultPfp}
        alt="User profile picture"
        className="rounded-full border-none"
      />
    );

  return (
    <img
      src={pfp}
      alt="User profile picture"
      className="absolute top-0 left-0 w-full h-full object-cover rounded-full border-none"
    />
  );
}

export default UserIcon;

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 4 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `RenderUserPfp`
Defined at character position 720


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `../../hooks/usePfp`
- `./user.svg`
- `./workspace.svg`

## Tests and Validation

- Test file: `frontend/src/components/UserIcon/index.jsx`
- Test file: `frontend/src/components/UserIcon/index.jsx`