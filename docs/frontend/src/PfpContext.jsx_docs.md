# Documentation: frontend/src/PfpContext.jsx

## File Metadata

- **Path**: `frontend/src/PfpContext.jsx`
- **Size**: 733 characters, 31 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React, { createContext, useState, useEffect } from "react";
import useUser from "./hooks/useUser";
import System from "./models/system";

export const PfpContext = createContext();

export function PfpProvider({ children }) {
  const [pfp, setPfp] = useState(null);
  const { user } = useUser();

  useEffect(() => {
    async function fetchPfp() {
      if (!user?.id) return;
      try {
        const pfpUrl = await System.fetchPfp(user.id);
        setPfp(pfpUrl);
      } catch (err) {
        setPfp(null);
        console.error("Failed to fetch pfp:", err);
      }
    }
    fetchPfp();
  }, [user?.id]);

  return (
    <PfpContext.Provider value={{ pfp, setPfp }}>
      {children}
    </PfpContext.Provider>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 3 import statements
**Exports**: 2 export statements

## Detailed Walkthrough

### Function: `PfpProvider`
Defined at character position 196

### Function: `fetchPfp`
Defined at character position 328


## Examples and Usage

**Exported members**: PfpContext, PfpProvider

Example usage:
```javascript
import { PfpContext } from './PfpContext';
// Use PfpContext here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `./hooks/useUser`
- `./models/system`

## Tests and Validation

- Test file: `frontend/src/PfpContext.jsx`
- Test file: `frontend/src/PfpContext.jsx`