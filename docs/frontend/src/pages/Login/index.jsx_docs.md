# Documentation: frontend/src/pages/Login/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/Login/index.jsx`
- **Size**: 1429 characters, 37 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React from "react";
import PasswordModal, { usePasswordModal } from "@/components/Modals/Password";
import { FullScreenLoader } from "@/components/Preloader";
import { Navigate } from "react-router-dom";
import paths from "@/utils/paths";
import useQuery from "@/hooks/useQuery";
import useSimpleSSO from "@/hooks/useSimpleSSO";

/**
 * Login page that handles both single and multi-user login.
 *
 * If Simple SSO is enabled and no login is allowed, the user will be redirected to the SSO login page
 * which may not have a token so the login will fail.
 *
 * @returns {JSX.Element}
 */
export default function Login() {
  const query = useQuery();
  const { loading: ssoLoading, ssoConfig } = useSimpleSSO();
  const { loading, requiresAuth, mode } = usePasswordModal(!!query.get("nt"));

  if (loading || ssoLoading) return <FullScreenLoader />;

  // If simple SSO is enabled and no login is allowed, redirect to the SSO login page.
  if (ssoConfig.enabled && ssoConfig.noLogin) {
    // If a noLoginRedirect is provided and no token is provided, redirect to that webpage.
    if (!!ssoConfig.noLoginRedirect && !query.has("token"))
      return window.location.replace(ssoConfig.noLoginRedirect);
    // Otherwise, redirect to the SSO login page.
    else return <Navigate to={paths.sso.login()} />;
  }

  if (requiresAuth === false) return <Navigate to={paths.home()} />;

  return <PasswordModal mode={mode} />;
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 7 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `Login`
Defined at character position 610
```
/**
 * Login page that handles both single and multi-user login.
 *
 * If Simple SSO is enabled and no login is allowed, the user will be redirected to the SSO login page
 * which may not have a token so the login will fail.
 *
 * @returns {JSX.Element}
 */
```


## Examples and Usage

**Exported members**: Login

Example usage:
```javascript
import { Login } from './index';
// Use Login here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@/components/Modals/Password`
- `@/components/Preloader`
- `react-router-dom`
- `@/utils/paths`
- `@/hooks/useQuery`
- `@/hooks/useSimpleSSO`

## Tests and Validation

- Test file: `frontend/src/pages/Login/index.jsx`
- Test file: `frontend/src/pages/Login/index.jsx`