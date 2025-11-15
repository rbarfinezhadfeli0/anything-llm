# Documentation: frontend/src/hooks/usePfp.js

## File Metadata

- **Path**: `frontend/src/hooks/usePfp.js`
- **Size**: 194 characters, 8 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import { useContext } from "react";
import { PfpContext } from "../PfpContext";

export default function usePfp() {
  const { pfp, setPfp } = useContext(PfpContext);
  return { pfp, setPfp };
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 2 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `usePfp`
Defined at character position 96


## Examples and Usage

**Exported members**: usePfp

Example usage:
```javascript
import { usePfp } from './usePfp';
// Use usePfp here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `../PfpContext`

## Tests and Validation

- Test file: `frontend/src/hooks/usePfp.js`
- Test file: `frontend/src/hooks/usePfp.js`
- Test file: `frontend/src/hooks/usePfp.js`