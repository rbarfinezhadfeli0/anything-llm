# Documentation: frontend/src/components/EmbeddingSelection/MistralAiOptions/index.jsx

## File Metadata

- **Path**: `frontend/src/components/EmbeddingSelection/MistralAiOptions/index.jsx`
- **Size**: 1708 characters, 45 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
export default function MistralAiOptions({ settings }) {
  return (
    <div className="w-full flex flex-col gap-y-4">
      <div className="w-full flex items-center gap-[36px] mt-1.5">
        <div className="flex flex-col w-60">
          <label className="text-white text-sm font-semibold block mb-3">
            API Key
          </label>
          <input
            type="password"
            name="MistralApiKey"
            className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
            placeholder="Mistral AI API Key"
            defaultValue={settings?.MistralApiKey ? "*".repeat(20) : ""}
            required={true}
            autoComplete="off"
            spellCheck={false}
          />
        </div>
        <div className="flex flex-col w-60">
          <label className="text-white text-sm font-semibold block mb-3">
            Model Preference
          </label>
          <select
            name="EmbeddingModelPref"
            required={true}
            defaultValue={settings?.EmbeddingModelPref}
            className="border-none bg-theme-settings-input-bg border-gray-500 text-white text-sm rounded-lg block w-full p-2.5"
          >
            <optgroup label="Available embedding models">
              {["mistral-embed"].map((model) => {
                return (
                  <option key={model} value={model}>
                    {model}
                  </option>
                );
              })}
            </optgroup>
          </select>
        </div>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `MistralAiOptions`
Defined at character position 15


## Examples and Usage

**Exported members**: MistralAiOptions

Example usage:
```javascript
import { MistralAiOptions } from './index';
// Use MistralAiOptions here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/components/EmbeddingSelection/MistralAiOptions/index.jsx`
- Test file: `frontend/src/components/EmbeddingSelection/MistralAiOptions/index.jsx`