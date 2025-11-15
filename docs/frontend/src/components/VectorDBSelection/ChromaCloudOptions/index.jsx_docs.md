# Documentation: frontend/src/components/VectorDBSelection/ChromaCloudOptions/index.jsx

## File Metadata

- **Path**: `frontend/src/components/VectorDBSelection/ChromaCloudOptions/index.jsx`
- **Size**: 2264 characters, 54 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
export default function ChromaCloudOptions({ settings }) {
  return (
    <div className="w-full flex flex-col gap-y-7">
      <div className="w-full flex items-center gap-[36px] mt-1.5">
        <div className="flex flex-col w-60">
          <label className="text-white text-sm font-semibold block mb-3">
            API Key
          </label>
          <input
            type="password"
            name="ChromaCloudApiKey"
            className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
            placeholder="ck-your-api-key-here"
            defaultValue={settings?.ChromaCloudApiKey ? "*".repeat(20) : ""}
            required={true}
            autoComplete="off"
            spellCheck={false}
          />
        </div>

        <div className="flex flex-col w-60">
          <label className="text-white text-sm font-semibold block mb-3">
            Tenant ID
          </label>
          <input
            name="ChromaCloudTenant"
            autoComplete="off"
            type="text"
            defaultValue={settings?.ChromaCloudTenant}
            className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
            placeholder="your-tenant-id-here"
            required={true}
          />
        </div>

        <div className="flex flex-col w-60">
          <label className="text-white text-sm font-semibold block mb-3">
            Database Name
          </label>
          <input
            name="ChromaCloudDatabase"
            autoComplete="off"
            type="text"
            defaultValue={settings?.ChromaCloudDatabase}
            className="border-none bg-theme-settings-input-bg text-white placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none block w-full p-2.5"
            placeholder="your-database-name"
            required={true}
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

### Function: `ChromaCloudOptions`
Defined at character position 15


## Examples and Usage

**Exported members**: ChromaCloudOptions

Example usage:
```javascript
import { ChromaCloudOptions } from './index';
// Use ChromaCloudOptions here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/components/VectorDBSelection/ChromaCloudOptions/index.jsx`
- Test file: `frontend/src/components/VectorDBSelection/ChromaCloudOptions/index.jsx`