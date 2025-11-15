# Documentation: frontend/src/pages/WorkspaceChat/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceChat/index.jsx`
- **Size**: 1859 characters, 61 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React, { useEffect, useState } from "react";
import { default as WorkspaceChatContainer } from "@/components/WorkspaceChat";
import Sidebar from "@/components/Sidebar";
import { useParams } from "react-router-dom";
import Workspace from "@/models/workspace";
import PasswordModal, { usePasswordModal } from "@/components/Modals/Password";
import { isMobile } from "react-device-detect";
import { FullScreenLoader } from "@/components/Preloader";
import { LAST_VISITED_WORKSPACE } from "@/utils/constants";

export default function WorkspaceChat() {
  const { loading, requiresAuth, mode } = usePasswordModal();

  if (loading) return <FullScreenLoader />;
  if (requiresAuth !== false) {
    return <>{requiresAuth !== null && <PasswordModal mode={mode} />}</>;
  }

  return <ShowWorkspaceChat />;
}

function ShowWorkspaceChat() {
  const { slug } = useParams();
  const [workspace, setWorkspace] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function getWorkspace() {
      if (!slug) return;
      const _workspace = await Workspace.bySlug(slug);
      if (!_workspace) return setLoading(false);

      const suggestedMessages = await Workspace.getSuggestedMessages(slug);
      const pfpUrl = await Workspace.fetchPfp(slug);
      setWorkspace({
        ..._workspace,
        suggestedMessages,
        pfpUrl,
      });
      setLoading(false);
      localStorage.setItem(
        LAST_VISITED_WORKSPACE,
        JSON.stringify({
          slug: _workspace.slug,
          name: _workspace.name,
        })
      );
    }
    getWorkspace();
  }, []);

  return (
    <>
      <div className="w-screen h-screen overflow-hidden bg-theme-bg-container flex">
        {!isMobile && <Sidebar />}
        <WorkspaceChatContainer loading={loading} workspace={workspace} />
      </div>
    </>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 9 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `WorkspaceChat`
Defined at character position 529

### Function: `ShowWorkspaceChat`
Defined at character position 809

### Function: `getWorkspace`
Defined at character position 997


## Examples and Usage

**Exported members**: WorkspaceChat

Example usage:
```javascript
import { WorkspaceChat } from './index';
// Use WorkspaceChat here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@/components/WorkspaceChat`
- `@/components/Sidebar`
- `react-router-dom`
- `@/models/workspace`
- `@/components/Modals/Password`
- `react-device-detect`
- `@/components/Preloader`
- `@/utils/constants`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceChat/index.jsx`
- Test file: `frontend/src/pages/WorkspaceChat/index.jsx`