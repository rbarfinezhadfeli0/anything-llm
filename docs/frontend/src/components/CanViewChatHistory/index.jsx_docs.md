# Documentation: frontend/src/components/CanViewChatHistory/index.jsx

## File Metadata

- **Path**: `frontend/src/components/CanViewChatHistory/index.jsx`
- **Size**: 1488 characters, 51 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useEffect, useState } from "react";
import { FullScreenLoader } from "@/components/Preloader";
import System from "@/models/system";
import paths from "@/utils/paths";

/**
 * Protects the view from system set ups who cannot view chat history.
 * If the user cannot view chat history, they are redirected to the home page.
 * @param {React.ReactNode} children
 */
export function CanViewChatHistory({ children }) {
  const { loading, viewable } = useCanViewChatHistory();
  if (loading) return <FullScreenLoader />;
  if (!viewable) {
    window.location.href = paths.home();
    return <FullScreenLoader />;
  }

  return <>{children}</>;
}

/**
 * Provides the `viewable` state to the children.
 * @returns {React.ReactNode}
 */
export function CanViewChatHistoryProvider({ children }) {
  const { loading, viewable } = useCanViewChatHistory();
  if (loading) return null;
  return <>{children({ viewable })}</>;
}

/**
 * Hook that fetches the can view chat history state from local storage or the system settings.
 * @returns {Promise<{viewable: boolean, error: string | null}>}
 */
export function useCanViewChatHistory() {
  const [loading, setLoading] = useState(true);
  const [viewable, setViewable] = useState(false);

  useEffect(() => {
    async function fetchViewable() {
      const { viewable } = await System.fetchCanViewChatHistory();
      setViewable(viewable);
      setLoading(false);
    }
    fetchViewable();
  }, []);

  return { loading, viewable };
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 4 import statements
**Exports**: 3 export statements

## Detailed Walkthrough

### Function: `CanViewChatHistory`
Defined at character position 380
```
/**
 * Protects the view from system set ups who cannot view chat history.
 * If the user cannot view chat history, they are redirected to the home page.
 * @param {React.ReactNode} children
 */
```

### Function: `CanViewChatHistoryProvider`
Defined at character position 747
```
/**
 * Provides the `viewable` state to the children.
 * @returns {React.ReactNode}
 */
```

### Function: `useCanViewChatHistory`
Defined at character position 1103
```
/**
 * Provides the `viewable` state to the children.
 * @returns {React.ReactNode}
 */
```

### Function: `fetchViewable`
Defined at character position 1262
```
/**
 * Hook that fetches the can view chat history state from local storage or the system settings.
 * @returns {Promise<{viewable: boolean, error: string | null}>}
 */
```


## Examples and Usage

**Exported members**: CanViewChatHistory, CanViewChatHistoryProvider, useCanViewChatHistory

Example usage:
```javascript
import { CanViewChatHistory } from './index';
// Use CanViewChatHistory here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@/components/Preloader`
- `@/models/system`
- `@/utils/paths`

## Tests and Validation

- Test file: `frontend/src/components/CanViewChatHistory/index.jsx`
- Test file: `frontend/src/components/CanViewChatHistory/index.jsx`