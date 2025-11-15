# Documentation: frontend/src/pages/WorkspaceSettings/ChatSettings/ChatTemperatureSettings/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceSettings/ChatSettings/ChatTemperatureSettings/index.jsx`
- **Size**: 1452 characters, 49 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useTranslation } from "react-i18next";
function recommendedSettings(provider = null) {
  switch (provider) {
    case "mistral":
      return { temp: 0 };
    default:
      return { temp: 0.7 };
  }
}

export default function ChatTemperatureSettings({
  settings,
  workspace,
  setHasChanges,
}) {
  const defaults = recommendedSettings(settings?.LLMProvider);
  const { t } = useTranslation();
  return (
    <div>
      <div className="flex flex-col">
        <label htmlFor="name" className="block input-label">
          {t("chat.temperature.title")}
        </label>
        <p className="text-white text-opacity-60 text-xs font-medium py-1.5">
          {t("chat.temperature.desc-start")}
          <br />
          {t("chat.temperature.desc-end")}
          <br />
          <br />
          <i>{t("chat.temperature.hint")}</i>
        </p>
      </div>
      <input
        name="openAiTemp"
        type="number"
        min={0.0}
        step={0.1}
        onWheel={(e) => e.target.blur()}
        defaultValue={workspace?.openAiTemp ?? defaults.temp}
        className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
        placeholder="0.7"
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

### Function: `recommendedSettings`
Defined at character position 48

### Function: `ChatTemperatureSettings`
Defined at character position 227


## Examples and Usage

**Exported members**: ChatTemperatureSettings

Example usage:
```javascript
import { ChatTemperatureSettings } from './index';
// Use ChatTemperatureSettings here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceSettings/ChatSettings/ChatTemperatureSettings/index.jsx`
- Test file: `frontend/src/pages/WorkspaceSettings/ChatSettings/ChatTemperatureSettings/index.jsx`