# Documentation: frontend/src/pages/WorkspaceSettings/VectorDatabase/MaxContextSnippets/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceSettings/VectorDatabase/MaxContextSnippets/index.jsx`
- **Size**: 1153 characters, 34 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useTranslation } from "react-i18next";

export default function MaxContextSnippets({ workspace, setHasChanges }) {
  const { t } = useTranslation();
  return (
    <div>
      <div className="flex flex-col">
        <label htmlFor="name" className="block input-label">
          {t("vector-workspace.snippets.title")}
        </label>
        <p className="text-white text-opacity-60 text-xs font-medium py-1.5">
          {t("vector-workspace.snippets.description")}
          <br />
          <i>{t("vector-workspace.snippets.recommend")}</i>
        </p>
      </div>
      <input
        name="topN"
        type="number"
        min={1}
        max={200}
        step={1}
        onWheel={(e) => e.target.blur()}
        defaultValue={workspace?.topN ?? 4}
        className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5 mt-2"
        placeholder="4"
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

### Function: `MaxContextSnippets`
Defined at character position 64


## Examples and Usage

**Exported members**: MaxContextSnippets

Example usage:
```javascript
import { MaxContextSnippets } from './index';
// Use MaxContextSnippets here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceSettings/VectorDatabase/MaxContextSnippets/index.jsx`
- Test file: `frontend/src/pages/WorkspaceSettings/VectorDatabase/MaxContextSnippets/index.jsx`