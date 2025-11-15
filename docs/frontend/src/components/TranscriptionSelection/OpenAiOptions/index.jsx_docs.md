# Documentation: frontend/src/components/TranscriptionSelection/OpenAiOptions/index.jsx

## File Metadata

- **Path**: `frontend/src/components/TranscriptionSelection/OpenAiOptions/index.jsx`
- **Size**: 1564 characters, 42 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useState } from "react";

export default function OpenAiWhisperOptions({ settings }) {
  const [inputValue, setInputValue] = useState(settings?.OpenAiKey);
  const [_openAIKey, setOpenAIKey] = useState(settings?.OpenAiKey);

  return (
    <div className="flex gap-x-7 gap-[36px] mt-1.5">
      <div className="flex flex-col w-60">
        <label className="text-white text-sm font-semibold block mb-3">
          API Key
        </label>
        <input
          type="password"
          name="OpenAiKey"
          className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
          placeholder="OpenAI API Key"
          defaultValue={settings?.OpenAiKey ? "*".repeat(20) : ""}
          required={true}
          autoComplete="off"
          spellCheck={false}
          onChange={(e) => setInputValue(e.target.value)}
          onBlur={() => setOpenAIKey(inputValue)}
        />
      </div>
      <div className="flex flex-col w-60">
        <label className="text-white text-sm font-semibold block mb-3">
          Whisper Model
        </label>
        <select
          disabled={true}
          className="border-none flex-shrink-0 bg-theme-settings-input-bg border-gray-500 text-white text-sm rounded-lg block w-full p-2.5"
        >
          <option disabled={true} selected={true}>
            Whisper Large
          </option>
        </select>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 1 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `OpenAiWhisperOptions`
Defined at character position 50


## Examples and Usage

**Exported members**: OpenAiWhisperOptions

Example usage:
```javascript
import { OpenAiWhisperOptions } from './index';
// Use OpenAiWhisperOptions here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`

## Tests and Validation

- Test file: `frontend/src/components/TranscriptionSelection/OpenAiOptions/index.jsx`
- Test file: `frontend/src/components/TranscriptionSelection/OpenAiOptions/index.jsx`