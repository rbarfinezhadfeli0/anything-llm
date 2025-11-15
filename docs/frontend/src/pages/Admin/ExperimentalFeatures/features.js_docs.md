# Documentation: frontend/src/pages/Admin/ExperimentalFeatures/features.js

## File Metadata

- **Path**: `frontend/src/pages/Admin/ExperimentalFeatures/features.js`
- **Size**: 464 characters, 17 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import LiveSyncToggle from "./Features/LiveSync/toggle";
import paths from "@/utils/paths";

export const configurableFeatures = {
  experimental_live_file_sync: {
    title: "Live Document Sync",
    component: LiveSyncToggle,
    key: "experimental_live_file_sync",
  },
  experimental_mobile_connections: {
    title: "AnythingLLM Mobile",
    href: paths.settings.mobileConnections(),
    key: "experimental_mobile_connections",
    autoEnabled: true,
  },
};

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript file
**Dependencies**: 2 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

**Exported members**: configurableFeatures

Example usage:
```javascript
import { configurableFeatures } from './features';
// Use configurableFeatures here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `./Features/LiveSync/toggle`
- `@/utils/paths`

## Tests and Validation

- Test file: `frontend/src/pages/Admin/ExperimentalFeatures/features.js`
- Test file: `frontend/src/pages/Admin/ExperimentalFeatures/features.js`
- Test file: `frontend/src/pages/Admin/ExperimentalFeatures/features.js`