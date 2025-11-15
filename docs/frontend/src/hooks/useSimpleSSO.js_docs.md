# Documentation: frontend/src/hooks/useSimpleSSO.js

## File Metadata

- **Path**: `frontend/src/hooks/useSimpleSSO.js`
- **Size**: 992 characters, 36 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
import { useEffect, useState } from "react";
import System from "@/models/system";

/**
 * Checks if Simple SSO is enabled and if the user should be redirected to the SSO login page.
 * @returns {{loading: boolean, ssoConfig: {enabled: boolean, noLogin: boolean, noLoginRedirect: string | null}}}
 */
export default function useSimpleSSO() {
  const [loading, setLoading] = useState(true);
  const [ssoConfig, setSsoConfig] = useState({
    enabled: false,
    noLogin: false,
    noLoginRedirect: null,
  });

  useEffect(() => {
    async function checkSsoConfig() {
      try {
        const settings = await System.keys();
        setSsoConfig({
          enabled: settings?.SimpleSSOEnabled,
          noLogin: settings?.SimpleSSONoLogin,
          noLoginRedirect: settings?.SimpleSSONoLoginRedirect,
        });
      } catch (e) {
        console.error(e);
      } finally {
        setLoading(false);
      }
    }
    checkSsoConfig();
  }, []);

  return { loading, ssoConfig };
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 2 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `useSimpleSSO`
Defined at character position 316
```
/**
 * Checks if Simple SSO is enabled and if the user should be redirected to the SSO login page.
 * @returns {{loading: boolean, ssoConfig: {enabled: boolean, noLogin: boolean, noLoginRedirect: string | null}}}
 */
```

### Function: `checkSsoConfig`
Defined at character position 535
```
/**
 * Checks if Simple SSO is enabled and if the user should be redirected to the SSO login page.
 * @returns {{loading: boolean, ssoConfig: {enabled: boolean, noLogin: boolean, noLoginRedirect: string | null}}}
 */
```


## Examples and Usage

**Exported members**: useSimpleSSO

Example usage:
```javascript
import { useSimpleSSO } from './useSimpleSSO';
// Use useSimpleSSO here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@/models/system`

## Tests and Validation

- Test file: `frontend/src/hooks/useSimpleSSO.js`
- Test file: `frontend/src/hooks/useSimpleSSO.js`
- Test file: `frontend/src/hooks/useSimpleSSO.js`