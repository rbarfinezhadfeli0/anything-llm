# Documentation: frontend/src/pages/WorkspaceSettings/GeneralAppearance/WorkspaceName/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceSettings/GeneralAppearance/WorkspaceName/index.jsx`
- **Size**: 1002 characters, 30 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useTranslation } from "react-i18next";

export default function WorkspaceName({ workspace, setHasChanges }) {
  const { t } = useTranslation();
  return (
    <div>
      <div className="flex flex-col">
        <label htmlFor="name" className="block input-label">
          {t("common.workspaces-name")}
        </label>
        <p className="text-white text-opacity-60 text-xs font-medium py-1.5">
          {t("general.names.description")}
        </p>
      </div>
      <input
        name="name"
        type="text"
        minLength={2}
        maxLength={80}
        defaultValue={workspace?.name}
        className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
        placeholder="My Workspace"
        required={true}
        autoComplete="off"
        onChange={() => setHasChanges(true)}
      />
    </div>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 1 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `WorkspaceName`
Defined at character position 64


## Examples and Usage

**Exported members**: WorkspaceName

Example usage:
```javascript
import { WorkspaceName } from './index';
// Use WorkspaceName here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceSettings/GeneralAppearance/WorkspaceName/index.jsx`
- Test file: `frontend/src/pages/WorkspaceSettings/GeneralAppearance/WorkspaceName/index.jsx`