# Documentation: frontend/src/hooks/useTextSize.js

## File Metadata

- **Path**: `frontend/src/hooks/useTextSize.js`
- **Size**: 1033 characters, 39 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import { useState, useEffect } from "react";

export default function useTextSize() {
  const [textSize, setTextSize] = useState("normal");
  const [textSizeClass, setTextSizeClass] = useState("text-[14px]");

  const getTextSizeClass = (size) => {
    switch (size) {
      case "small":
        return "text-[12px]";
      case "large":
        return "text-[18px]";
      default:
        return "text-[14px]";
    }
  };

  useEffect(() => {
    const storedTextSize = window.localStorage.getItem("anythingllm_text_size");
    if (storedTextSize) {
      setTextSize(storedTextSize);
      setTextSizeClass(getTextSizeClass(storedTextSize));
    }

    const handleTextSizeChange = (event) => {
      const size = event.detail;
      setTextSize(size);
      setTextSizeClass(getTextSizeClass(size));
    };

    window.addEventListener("textSizeChange", handleTextSizeChange);
    return () => {
      window.removeEventListener("textSizeChange", handleTextSizeChange);
    };
  }, []);

  return { textSize, textSizeClass };
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 1 import statements
**Exports**: 1 export statements
**Functions**: 2 function(s) defined

## Detailed Walkthrough

### Function: `useTextSize`
Defined at character position 61

### Function: `getTextSizeClass`
Defined at character position 212

### Function: `handleTextSizeChange`
Defined at character position 657


## Examples and Usage

**Exported members**: useTextSize

Example usage:
```javascript
import { useTextSize } from './useTextSize';
// Use useTextSize here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`

## Tests and Validation

- Test file: `frontend/src/hooks/useTextSize.js`
- Test file: `frontend/src/hooks/useTextSize.js`
- Test file: `frontend/src/hooks/useTextSize.js`