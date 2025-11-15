# Documentation: frontend/src/components/TranscriptionSelection/NativeTranscriptionOptions/index.jsx

## File Metadata

- **Path**: `frontend/src/components/TranscriptionSelection/NativeTranscriptionOptions/index.jsx`
- **Size**: 2587 characters, 89 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useState } from "react";
import { useTranslation } from "react-i18next";
import { Gauge } from "@phosphor-icons/react";

export default function NativeTranscriptionOptions({ settings }) {
  const { t } = useTranslation();
  const [model, setModel] = useState(settings?.WhisperModelPref);

  return (
    <div className="w-full flex flex-col gap-y-4">
      <LocalWarning model={model} />
      <div className="w-full flex items-center gap-4">
        <div className="flex flex-col w-60">
          <label className="text-white text-sm font-semibold block mb-3">
            {t("common.selection")}
          </label>
          <select
            name="WhisperModelPref"
            defaultValue={model}
            onChange={(e) => setModel(e.target.value)}
            className="border-none bg-theme-settings-input-bg border-gray-500 text-white text-sm rounded-lg block w-full p-2.5"
          >
            {["Xenova/whisper-small", "Xenova/whisper-large"].map(
              (value, i) => {
                return (
                  <option key={i} value={value}>
                    {value}
                  </option>
                );
              }
            )}
          </select>
        </div>
      </div>
    </div>
  );
}

function LocalWarning({ model }) {
  switch (model) {
    case "Xenova/whisper-small":
      return <WhisperSmall />;
    case "Xenova/whisper-large":
      return <WhisperLarge />;
    default:
      return <WhisperSmall />;
  }
}

function WhisperSmall() {
  const { t } = useTranslation();

  return (
    <div className="flex flex-col md:flex-row md:items-center gap-x-2 text-white mb-4 bg-blue-800/30 w-fit rounded-lg px-4 py-2">
      <div className="gap-x-2 flex items-center">
        <Gauge size={25} />
        <p className="text-sm">
          {t("transcription.warn-start")}
          <br />
          {t("transcription.warn-recommend")}
          <br />
          <br />
          <i>{t("transcription.warn-end")} (250mb)</i>
        </p>
      </div>
    </div>
  );
}

function WhisperLarge() {
  const { t } = useTranslation();

  return (
    <div className="flex flex-col md:flex-row md:items-center gap-x-2 text-white mb-4 bg-blue-800/30 w-fit rounded-lg px-4 py-2">
      <div className="gap-x-2 flex items-center">
        <Gauge size={25} />
        <p className="text-sm">
          {t("transcription.warn-start")}
          <br />
          {t("transcription.warn-recommend")}
          <br />
          <br />
          <i>{t("transcription.warn-end")} (1.56GB)</i>
        </p>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 3 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `NativeTranscriptionOptions`
Defined at character position 145

### Function: `LocalWarning`
Defined at character position 1252

### Function: `WhisperSmall`
Defined at character position 1485

### Function: `WhisperLarge`
Defined at character position 2036


## Examples and Usage

**Exported members**: NativeTranscriptionOptions

Example usage:
```javascript
import { NativeTranscriptionOptions } from './index';
// Use NativeTranscriptionOptions here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `react-i18next`
- `@phosphor-icons/react`

## Tests and Validation

- Test file: `frontend/src/components/TranscriptionSelection/NativeTranscriptionOptions/index.jsx`
- Test file: `frontend/src/components/TranscriptionSelection/NativeTranscriptionOptions/index.jsx`