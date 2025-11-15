# Documentation: frontend/src/pages/Main/Home/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/Main/Home/index.jsx`
- **Size**: 879 characters, 27 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React from "react";
import QuickLinks from "./QuickLinks";
import ExploreFeatures from "./ExploreFeatures";
import Updates from "./Updates";
import Resources from "./Resources";
import Checklist from "./Checklist";
import { isMobile } from "react-device-detect";

export default function Home() {
  return (
    <div
      style={{ height: isMobile ? "100%" : "calc(100% - 32px)" }}
      className="relative md:ml-[2px] md:mr-[16px] md:my-[16px] md:rounded-[16px] bg-theme-bg-container w-full h-full"
    >
      <div className="w-full h-full flex flex-col items-center overflow-y-auto no-scroll">
        <div className="w-full max-w-[1200px] flex flex-col gap-y-[24px] p-4 pt-16 md:p-12 md:pt-11">
          <Checklist />
          <QuickLinks />
          <ExploreFeatures />
          <Updates />
          <Resources />
        </div>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 7 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `Home`
Defined at character position 286


## Examples and Usage

**Exported members**: Home

Example usage:
```javascript
import { Home } from './index';
// Use Home here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `./QuickLinks`
- `./ExploreFeatures`
- `./Updates`
- `./Resources`
- `./Checklist`
- `react-device-detect`

## Tests and Validation

- Test file: `frontend/src/pages/Main/Home/index.jsx`
- Test file: `frontend/src/pages/Main/Home/index.jsx`