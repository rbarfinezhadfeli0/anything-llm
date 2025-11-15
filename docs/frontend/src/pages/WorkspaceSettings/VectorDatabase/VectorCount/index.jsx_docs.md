# Documentation: frontend/src/pages/WorkspaceSettings/VectorDatabase/VectorCount/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/WorkspaceSettings/VectorDatabase/VectorCount/index.jsx`
- **Size**: 1171 characters, 39 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import PreLoader from "@/components/Preloader";
import System from "@/models/system";
import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";

export default function VectorCount({ reload, workspace }) {
  const [totalVectors, setTotalVectors] = useState(null);
  const { t } = useTranslation();

  useEffect(() => {
    async function fetchVectorCount() {
      const totalVectors = await System.totalIndexes(workspace.slug);
      setTotalVectors(totalVectors);
    }
    fetchVectorCount();
  }, [workspace?.slug, reload]);

  if (totalVectors === null)
    return (
      <div>
        <h3 className="input-label">{t("general.vector.title")}</h3>
        <p className="text-white text-opacity-60 text-xs font-medium py-1">
          {t("general.vector.description")}
        </p>
        <div className="text-white text-opacity-60 text-sm font-medium">
          <PreLoader size="4" />
        </div>
      </div>
    );
  return (
    <div>
      <h3 className="input-label">{t("general.vector.title")}</h3>
      <p className="text-white text-opacity-60 text-sm font-medium">
        {totalVectors}
      </p>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 4 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `VectorCount`
Defined at character position 195

### Function: `fetchVectorCount`
Defined at character position 358


## Examples and Usage

**Exported members**: VectorCount

Example usage:
```javascript
import { VectorCount } from './index';
// Use VectorCount here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/components/Preloader`
- `@/models/system`
- `react`
- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/pages/WorkspaceSettings/VectorDatabase/VectorCount/index.jsx`
- Test file: `frontend/src/pages/WorkspaceSettings/VectorDatabase/VectorCount/index.jsx`