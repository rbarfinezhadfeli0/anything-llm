# Documentation: frontend/src/pages/OnboardingFlow/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/OnboardingFlow/index.jsx`
- **Size**: 576 characters, 22 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React from "react";
import OnboardingSteps, { OnboardingLayout } from "./Steps";
import { useParams } from "react-router-dom";

export default function OnboardingFlow() {
  const { step } = useParams();
  const StepPage = OnboardingSteps[step || "home"];
  if (step === "home" || !step) return <StepPage />;

  return (
    <OnboardingLayout>
      {(setHeader, setBackBtn, setForwardBtn) => (
        <StepPage
          setHeader={setHeader}
          setBackBtn={setBackBtn}
          setForwardBtn={setForwardBtn}
        />
      )}
    </OnboardingLayout>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 3 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `OnboardingFlow`
Defined at character position 150


## Examples and Usage

**Exported members**: OnboardingFlow

Example usage:
```javascript
import { OnboardingFlow } from './index';
// Use OnboardingFlow here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `./Steps`
- `react-router-dom`

## Tests and Validation

- Test file: `frontend/src/pages/OnboardingFlow/index.jsx`
- Test file: `frontend/src/pages/OnboardingFlow/index.jsx`