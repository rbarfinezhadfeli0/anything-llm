# Documentation: frontend/src/AuthContext.jsx

## File Metadata

- **Path**: `frontend/src/AuthContext.jsx`
- **Size**: 1055 characters, 33 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React, { useState, createContext } from "react";
import { AUTH_TIMESTAMP, AUTH_TOKEN, AUTH_USER } from "@/utils/constants";

export const AuthContext = createContext(null);
export function AuthProvider(props) {
  const localUser = localStorage.getItem(AUTH_USER);
  const localAuthToken = localStorage.getItem(AUTH_TOKEN);
  const [store, setStore] = useState({
    user: localUser ? JSON.parse(localUser) : null,
    authToken: localAuthToken ? localAuthToken : null,
  });

  const [actions] = useState({
    updateUser: (user, authToken = "") => {
      localStorage.setItem(AUTH_USER, JSON.stringify(user));
      localStorage.setItem(AUTH_TOKEN, authToken);
      setStore({ user, authToken });
    },
    unsetUser: () => {
      localStorage.removeItem(AUTH_USER);
      localStorage.removeItem(AUTH_TOKEN);
      localStorage.removeItem(AUTH_TIMESTAMP);
      setStore({ user: null, authToken: null });
    },
  });

  return (
    <AuthContext.Provider value={{ store, actions }}>
      {props.children}
    </AuthContext.Provider>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 2 import statements
**Exports**: 2 export statements

## Detailed Walkthrough

### Function: `AuthProvider`
Defined at character position 187


## Examples and Usage

**Exported members**: AuthContext, AuthProvider

Example usage:
```javascript
import { AuthContext } from './AuthContext';
// Use AuthContext here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@/utils/constants`

## Tests and Validation

- Test file: `frontend/src/AuthContext.jsx`
- Test file: `frontend/src/AuthContext.jsx`