# Documentation: frontend/src/pages/WorkspaceSettings/VectorDatabase/ResetDatabase/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceSettings/VectorDatabase/ResetDatabase/index.jsx`
- **Size**: 1474 characters, 49 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useState } from "react";
import Workspace from "@/models/workspace";
import showToast from "@/utils/toast";
import { useTranslation } from "react-i18next";

export default function ResetDatabase({ workspace }) {
  const [deleting, setDeleting] = useState(false);
  const { t } = useTranslation();
  const resetVectorDatabase = async () => {
    if (!window.confirm(`${t("vector-workspace.reset.confirm")}`)) return false;

    setDeleting(true);
    const success = await Workspace.wipeVectorDb(workspace.slug);
    if (!success) {
      showToast(
        t("vector-workspace.reset.error"),
        t("vector-workspace.common.error"),
        {
          clear: true,
        }
      );
      setDeleting(false);
      return;
    }

    showToast(
      t("vector-workspace.reset.success"),
      t("vector-workspace.common.success"),
      {
        clear: true,
      }
    );
    setDeleting(false);
  };

  return (
    <button
      disabled={deleting}
      onClick={resetVectorDatabase}
      type="button"
      className="w-60 transition-all duration-300 border border-transparent rounded-lg whitespace-nowrap text-sm px-5 py-2.5 focus:z-10 bg-red-500/25 text-red-200 light:text-red-500 hover:light:text-[#FFFFFF] hover:text-[#FFFFFF] hover:bg-red-600 disabled:bg-red-600 disabled:text-red-200 disabled:animate-pulse"
    >
      {deleting
        ? t("vector-workspace.reset.resetting")
        : t("vector-workspace.reset.reset")}
    </button>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 4 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `ResetDatabase`
Defined at character position 181

### Function: `resetVectorDatabase`
Defined at character position 308


## Examples and Usage

**Exported members**: ResetDatabase

Example usage:
```javascript
import { ResetDatabase } from './index';
// Use ResetDatabase here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@/models/workspace`
- `@/utils/toast`
- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceSettings/VectorDatabase/ResetDatabase/index.jsx`
- Test file: `frontend/src/pages/WorkspaceSettings/VectorDatabase/ResetDatabase/index.jsx`