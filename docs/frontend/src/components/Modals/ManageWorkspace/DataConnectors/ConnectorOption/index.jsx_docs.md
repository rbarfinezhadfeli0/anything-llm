# Documentation: frontend/src/components/Modals/ManageWorkspace/DataConnectors/ConnectorOption/index.jsx

## File Metadata

- **Path**: `frontend/src/components/Modals/ManageWorkspace/DataConnectors/ConnectorOption/index.jsx`
- **Size**: 757 characters, 26 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
export default function ConnectorOption({
  slug,
  selectedConnector,
  setSelectedConnector,
  image,
  name,
  description,
}) {
  return (
    <button
      onClick={() => setSelectedConnector(slug)}
      className={`border-none flex text-left gap-x-3.5 items-center py-2 px-4 hover:bg-theme-file-picker-hover ${
        selectedConnector === slug ? "bg-theme-file-picker-hover" : ""
      } rounded-lg cursor-pointer w-full`}
    >
      <img src={image} alt={name} className="w-[40px] h-[40px] rounded-md" />
      <div className="flex flex-col">
        <div className="text-white font-bold text-[14px]">{name}</div>
        <div>
          <p className="text-[12px] text-white/60">{description}</p>
        </div>
      </div>
    </button>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `ConnectorOption`
Defined at character position 15


## Examples and Usage

**Exported members**: ConnectorOption

Example usage:
```javascript
import { ConnectorOption } from './index';
// Use ConnectorOption here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/components/Modals/ManageWorkspace/DataConnectors/ConnectorOption/index.jsx`
- Test file: `frontend/src/components/Modals/ManageWorkspace/DataConnectors/ConnectorOption/index.jsx`