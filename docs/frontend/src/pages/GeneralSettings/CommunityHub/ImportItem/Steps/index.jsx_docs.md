# Documentation: frontend/src/pages/GeneralSettings/CommunityHub/ImportItem/Steps/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/GeneralSettings/CommunityHub/ImportItem/Steps/index.jsx`
- **Size**: 2022 characters, 78 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { isMobile } from "react-device-detect";
import { useEffect, useState } from "react";
import Sidebar from "@/components/SettingsSidebar";
import Introduction from "./Introduction";
import PullAndReview from "./PullAndReview";
import Completed from "./Completed";
import useQuery from "@/hooks/useQuery";

const CommunityHubImportItemSteps = {
  itemId: {
    key: "itemId",
    name: "1. Paste in Item ID",
    next: () => "validation",
    component: ({ settings, setSettings, setStep }) => (
      <Introduction
        settings={settings}
        setSettings={setSettings}
        setStep={setStep}
      />
    ),
  },
  validation: {
    key: "validation",
    name: "2. Review item",
    next: () => "completed",
    component: ({ settings, setSettings, setStep }) => (
      <PullAndReview
        settings={settings}
        setSettings={setSettings}
        setStep={setStep}
      />
    ),
  },
  completed: {
    key: "completed",
    name: "3. Completed",
    component: ({ settings, setSettings, setStep }) => (
      <Completed
        settings={settings}
        setSettings={setSettings}
        setStep={setStep}
      />
    ),
  },
};

export function CommunityHubImportItemLayout({ setStep, children }) {
  const query = useQuery();
  const [settings, setSettings] = useState({
    itemId: null,
    item: null,
  });

  useEffect(() => {
    function autoForward() {
      if (query.get("id")) {
        setSettings({ itemId: query.get("id") });
        setStep(CommunityHubImportItemSteps.itemId.next());
      }
    }
    autoForward();
  }, []);

  return (
    <div className="w-screen h-screen overflow-hidden bg-theme-bg-container flex md:mt-0 mt-6">
      <Sidebar />
      <div
        style={{ height: isMobile ? "100%" : "calc(100% - 32px)" }}
        className="relative md:ml-[2px] md:mr-[16px] md:my-[16px] md:rounded-[16px] w-full h-full flex"
      >
        {children(settings, setSettings, setStep)}
      </div>
    </div>
  );
}

export default CommunityHubImportItemSteps;

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 7 import statements
**Exports**: 2 export statements

## Detailed Walkthrough

### Function: `CommunityHubImportItemLayout`
Defined at character position 1170

### Function: `autoForward`
Defined at character position 1371


## Examples and Usage

**Exported members**: CommunityHubImportItemLayout

Example usage:
```javascript
import { CommunityHubImportItemLayout } from './index';
// Use CommunityHubImportItemLayout here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react-device-detect`
- `react`
- `@/components/SettingsSidebar`
- `./Introduction`
- `./PullAndReview`
- `./Completed`
- `@/hooks/useQuery`

## Tests and Validation

- Test file: `frontend/src/pages/GeneralSettings/CommunityHub/ImportItem/Steps/index.jsx`
- Test file: `frontend/src/pages/GeneralSettings/CommunityHub/ImportItem/Steps/index.jsx`