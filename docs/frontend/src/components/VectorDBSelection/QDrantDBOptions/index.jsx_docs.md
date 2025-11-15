# Documentation: frontend/src/components/VectorDBSelection/QDrantDBOptions/index.jsx

## File Metadata

- **Path**: `frontend/src/components/VectorDBSelection/QDrantDBOptions/index.jsx`
- **Size**: 1569 characters, 39 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
export default function QDrantDBOptions({ settings }) {
  return (
    <div className="w-full flex flex-col gap-y-7">
      <div className="w-full flex items-center gap-[36px] mt-1.5">
        <div className="flex flex-col w-60">
          <label className="text-white text-sm font-semibold block mb-3">
            QDrant API Endpoint
          </label>
          <input
            type="url"
            name="QdrantEndpoint"
            className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
            placeholder="http://localhost:6633"
            defaultValue={settings?.QdrantEndpoint}
            required={true}
            autoComplete="off"
            spellCheck={false}
          />
        </div>

        <div className="flex flex-col w-60">
          <label className="text-white text-sm font-semibold block mb-3">
            API Key
          </label>
          <input
            type="password"
            name="QdrantApiKey"
            className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
            placeholder="wOeqxsYP4....1244sba"
            defaultValue={settings?.QdrantApiKey}
            autoComplete="off"
            spellCheck={false}
          />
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

### Function: `QDrantDBOptions`
Defined at character position 15


## Examples and Usage

**Exported members**: QDrantDBOptions

Example usage:
```javascript
import { QDrantDBOptions } from './index';
// Use QDrantDBOptions here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/components/VectorDBSelection/QDrantDBOptions/index.jsx`
- Test file: `frontend/src/components/VectorDBSelection/QDrantDBOptions/index.jsx`