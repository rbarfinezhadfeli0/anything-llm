# Documentation: frontend/src/components/Modals/ManageWorkspace/Documents/Directory/FolderSelectionPopup/index.jsx

## File Metadata

- **Path**: `frontend/src/components/Modals/ManageWorkspace/Documents/Directory/FolderSelectionPopup/index.jsx`
- **Size**: 730 characters, 25 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { middleTruncate } from "@/utils/directories";

export default function FolderSelectionPopup({ folders, onSelect, onClose }) {
  const handleFolderSelect = (folder) => {
    onSelect(folder);
    onClose();
  };

  return (
    <div className="absolute bottom-full left-0 mb-2 bg-white rounded-lg shadow-lg max-h-40 overflow-y-auto no-scroll">
      <ul>
        {folders.map((folder) => (
          <li
            key={folder.name}
            onClick={() => handleFolderSelect(folder)}
            className="px-4 py-2 text-xs text-gray-700 hover:bg-gray-200 rounded-lg cursor-pointer whitespace-nowrap"
          >
            {middleTruncate(folder.name, 25)}
          </li>
        ))}
      </ul>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 1 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `FolderSelectionPopup`
Defined at character position 70

### Function: `handleFolderSelect`
Defined at character position 136


## Examples and Usage

**Exported members**: FolderSelectionPopup

Example usage:
```javascript
import { FolderSelectionPopup } from './index';
// Use FolderSelectionPopup here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/utils/directories`

## Tests and Validation

- Test file: `frontend/src/components/Modals/ManageWorkspace/Documents/Directory/FolderSelectionPopup/index.jsx`
- Test file: `frontend/src/components/Modals/ManageWorkspace/Documents/Directory/FolderSelectionPopup/index.jsx`