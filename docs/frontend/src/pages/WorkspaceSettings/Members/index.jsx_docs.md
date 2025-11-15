# Documentation: frontend/src/pages/WorkspaceSettings/Members/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceSettings/Members/index.jsx`
- **Size**: 2945 characters, 92 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import ModalWrapper from "@/components/ModalWrapper";
import { useModal } from "@/hooks/useModal";
import Admin from "@/models/admin";
import { useEffect, useState } from "react";
import * as Skeleton from "react-loading-skeleton";
import AddMemberModal from "./AddMemberModal";
import WorkspaceMemberRow from "./WorkspaceMemberRow";
import CTAButton from "@/components/lib/CTAButton";

export default function Members({ workspace }) {
  const [loading, setLoading] = useState(true);
  const [users, setUsers] = useState([]);
  const [workspaceUsers, setWorkspaceUsers] = useState([]);
  const [adminWorkspace, setAdminWorkspace] = useState(null);

  const { isOpen, openModal, closeModal } = useModal();
  useEffect(() => {
    async function fetchData() {
      const _users = await Admin.users();
      const workspaceUsers = await Admin.workspaceUsers(workspace.id);
      const adminWorkspaces = await Admin.workspaces();
      setAdminWorkspace(
        adminWorkspaces.find(
          (adminWorkspace) => adminWorkspace.id === workspace.id
        )
      );
      setWorkspaceUsers(workspaceUsers);
      setUsers(_users);
      setLoading(false);
    }
    fetchData();
  }, [workspace]);

  if (loading) {
    return (
      <Skeleton.default
        height="80vh"
        width="100%"
        highlightColor="var(--theme-bg-primary)"
        baseColor="var(--theme-bg-secondary)"
        count={1}
        className="w-full p-4 rounded-b-2xl rounded-tr-2xl rounded-tl-sm mt-6"
        containerClassName="flex w-full"
      />
    );
  }

  return (
    <div className="flex justify-between -mt-3">
      <table className="w-full max-w-[700px] text-sm text-left rounded-lg">
        <thead className="text-white text-opacity-80 text-xs leading-[18px] font-bold uppercase border-white/10 border-b border-opacity-60">
          <tr>
            <th scope="col" className="px-6 py-3 rounded-tl-lg">
              Username
            </th>
            <th scope="col" className="px-6 py-3">
              Role
            </th>
            <th scope="col" className="px-6 py-3">
              Date Added
            </th>
            <th scope="col" className="px-6 py-3 rounded-tr-lg">
              {" "}
            </th>
          </tr>
        </thead>
        <tbody>
          {workspaceUsers.length > 0 ? (
            workspaceUsers.map((user, index) => (
              <WorkspaceMemberRow key={index} user={user} />
            ))
          ) : (
            <tr>
              <td className="text-center py-4 text-white/80" colSpan="4">
                No workspace members
              </td>
            </tr>
          )}
        </tbody>
      </table>
      <CTAButton onClick={openModal}>Manage Users</CTAButton>
      <ModalWrapper isOpen={isOpen}>
        <AddMemberModal
          closeModal={closeModal}
          users={users}
          workspace={adminWorkspace}
        />
      </ModalWrapper>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 8 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `Members`
Defined at character position 402

### Function: `fetchData`
Defined at character position 729


## Examples and Usage

**Exported members**: Members

Example usage:
```javascript
import { Members } from './index';
// Use Members here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/components/ModalWrapper`
- `@/hooks/useModal`
- `@/models/admin`
- `react`
- `react-loading-skeleton`
- `./AddMemberModal`
- `./WorkspaceMemberRow`
- `@/components/lib/CTAButton`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceSettings/Members/index.jsx`
- Test file: `frontend/src/pages/WorkspaceSettings/Members/index.jsx`