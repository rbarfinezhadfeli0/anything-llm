# Documentation: frontend/src/hooks/useCopyText.js

## File Metadata

- **Path**: `frontend/src/hooks/useCopyText.js`
- **Size**: 371 characters, 16 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import { useState } from "react";

export default function useCopyText(delay = 2500) {
  const [copied, setCopied] = useState(false);
  const copyText = async (content) => {
    if (!content) return;
    navigator?.clipboard?.writeText(content);
    setCopied(content);
    setTimeout(() => {
      setCopied(false);
    }, delay);
  };

  return { copyText, copied };
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 1 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `useCopyText`
Defined at character position 50

### Function: `copyText`
Defined at character position 136


## Examples and Usage

**Exported members**: useCopyText

Example usage:
```javascript
import { useCopyText } from './useCopyText';
// Use useCopyText here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`

## Tests and Validation

- Test file: `frontend/src/hooks/useCopyText.js`
- Test file: `frontend/src/hooks/useCopyText.js`
- Test file: `frontend/src/hooks/useCopyText.js`