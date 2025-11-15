# Documentation: frontend/src/pages/WorkspaceSettings/ChatSettings/ChatHistorySettings/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceSettings/ChatSettings/ChatHistorySettings/index.jsx`
- **Size**: 1162 characters, 33 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useTranslation } from "react-i18next";
export default function ChatHistorySettings({ workspace, setHasChanges }) {
  const { t } = useTranslation();
  return (
    <div>
      <div className="flex flex-col gap-y-1 mb-4">
        <label htmlFor="name" className="block mb-2 input-label">
          {t("chat.history.title")}
        </label>
        <p className="text-white text-opacity-60 text-xs font-medium">
          {t("chat.history.desc-start")}
          <i> {t("chat.history.recommend")} </i>
          {t("chat.history.desc-end")}
        </p>
      </div>
      <input
        name="openAiHistory"
        type="number"
        min={1}
        max={45}
        step={1}
        onWheel={(e) => e.target.blur()}
        defaultValue={workspace?.openAiHistory ?? 20}
        className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
        placeholder="20"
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

### Function: `ChatHistorySettings`
Defined at character position 63


## Examples and Usage

**Exported members**: ChatHistorySettings

Example usage:
```javascript
import { ChatHistorySettings } from './index';
// Use ChatHistorySettings here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceSettings/ChatSettings/ChatHistorySettings/index.jsx`
- Test file: `frontend/src/pages/WorkspaceSettings/ChatSettings/ChatHistorySettings/index.jsx`