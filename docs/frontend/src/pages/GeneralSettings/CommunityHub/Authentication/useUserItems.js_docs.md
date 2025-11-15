# Documentation: frontend/src/pages/GeneralSettings/CommunityHub/Authentication/useUserItems.js

## File Metadata

- **Path**: `frontend/src/pages/GeneralSettings/CommunityHub/Authentication/useUserItems.js`
- **Size**: 1052 characters, 41 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import { useState, useEffect } from "react";
import CommunityHub from "@/models/communityHub";

const DEFAULT_USER_ITEMS = {
  createdByMe: {
    agentSkills: { items: [] },
    systemPrompts: { items: [] },
    slashCommands: { items: [] },
    agentFlows: { items: [] },
  },
  teamItems: [],
};

export function useUserItems({ connectionKey }) {
  const [loading, setLoading] = useState(true);
  const [userItems, setUserItems] = useState(DEFAULT_USER_ITEMS);

  useEffect(() => {
    const fetchData = async () => {
      console.log("fetching user items", connectionKey);
      if (!connectionKey) return;
      setLoading(true);
      try {
        const { success, createdByMe, teamItems } =
          await CommunityHub.fetchUserItems();
        if (success) {
          setUserItems({ createdByMe, teamItems });
        }
      } catch (error) {
        console.error("Error fetching user items:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [connectionKey]);

  return { loading, userItems };
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 2 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `useUserItems`
Defined at character position 306

### Function: `fetchData`
Defined at character position 488


## Examples and Usage

**Exported members**: useUserItems

Example usage:
```javascript
import { useUserItems } from './useUserItems';
// Use useUserItems here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@/models/communityHub`

## Tests and Validation

- Test file: `frontend/src/pages/GeneralSettings/CommunityHub/Authentication/useUserItems.js`
- Test file: `frontend/src/pages/GeneralSettings/CommunityHub/Authentication/useUserItems.js`
- Test file: `frontend/src/pages/GeneralSettings/CommunityHub/Authentication/useUserItems.js`