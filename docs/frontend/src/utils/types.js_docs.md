# Documentation: frontend/src/utils/types.js

## File Metadata

- **Path**: `frontend/src/utils/types.js`
- **Size**: 428 characters, 20 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
export function castToType(key, value) {
  const definitions = {
    openAiTemp: {
      cast: (value) => Number(value),
    },
    openAiHistory: {
      cast: (value) => Number(value),
    },
    similarityThreshold: {
      cast: (value) => parseFloat(value),
    },
    topN: {
      cast: (value) => Number(value),
    },
  };

  if (!definitions.hasOwnProperty(key)) return value;
  return definitions[key].cast(value);
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript file
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `castToType`
Defined at character position 7


## Examples and Usage

**Exported members**: castToType

Example usage:
```javascript
import { castToType } from './types';
// Use castToType here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/utils/types.js`
- Test file: `frontend/src/utils/types.js`
- Test file: `frontend/src/utils/types.js`