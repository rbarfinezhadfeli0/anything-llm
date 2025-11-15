# Documentation: frontend/src/LogoContext.jsx

## File Metadata

- **Path**: `frontend/src/LogoContext.jsx`
- **Size**: 1915 characters, 58 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { createContext, useEffect, useState } from "react";
import AnythingLLM from "./media/logo/anything-llm.png";
import AnythingLLMDark from "./media/logo/anything-llm-dark.png";
import DefaultLoginLogoLight from "./media/illustrations/login-logo.svg";
import DefaultLoginLogoDark from "./media/illustrations/login-logo-light.svg";
import System from "./models/system";

export const REFETCH_LOGO_EVENT = "refetch-logo";
export const LogoContext = createContext();

export function LogoProvider({ children }) {
  const [logo, setLogo] = useState("");
  const [loginLogo, setLoginLogo] = useState("");
  const [isCustomLogo, setIsCustomLogo] = useState(false);
  const DefaultLoginLogo =
    localStorage.getItem("theme") !== "default"
      ? DefaultLoginLogoDark
      : DefaultLoginLogoLight;

  async function fetchInstanceLogo() {
    try {
      const { isCustomLogo, logoURL } = await System.fetchLogo();
      if (logoURL) {
        setLogo(logoURL);
        setLoginLogo(isCustomLogo ? logoURL : DefaultLoginLogo);
        setIsCustomLogo(isCustomLogo);
      } else {
        localStorage.getItem("theme") !== "default"
          ? setLogo(AnythingLLMDark)
          : setLogo(AnythingLLM);
        setLoginLogo(DefaultLoginLogo);
        setIsCustomLogo(false);
      }
    } catch (err) {
      localStorage.getItem("theme") !== "default"
        ? setLogo(AnythingLLMDark)
        : setLogo(AnythingLLM);
      setLoginLogo(DefaultLoginLogo);
      setIsCustomLogo(false);
      console.error("Failed to fetch logo:", err);
    }
  }

  useEffect(() => {
    fetchInstanceLogo();
    window.addEventListener(REFETCH_LOGO_EVENT, fetchInstanceLogo);
    return () => {
      window.removeEventListener(REFETCH_LOGO_EVENT, fetchInstanceLogo);
    };
  }, []);

  return (
    <LogoContext.Provider value={{ logo, setLogo, loginLogo, isCustomLogo }}>
      {children}
    </LogoContext.Provider>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 6 import statements
**Exports**: 3 export statements

## Detailed Walkthrough

### Function: `LogoProvider`
Defined at character position 477

### Function: `fetchInstanceLogo`
Defined at character position 802


## Examples and Usage

**Exported members**: REFETCH_LOGO_EVENT, LogoContext, LogoProvider

Example usage:
```javascript
import { REFETCH_LOGO_EVENT } from './LogoContext';
// Use REFETCH_LOGO_EVENT here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `./media/logo/anything-llm.png`
- `./media/logo/anything-llm-dark.png`
- `./media/illustrations/login-logo.svg`
- `./media/illustrations/login-logo-light.svg`
- `./models/system`

## Tests and Validation

- Test file: `frontend/src/LogoContext.jsx`
- Test file: `frontend/src/LogoContext.jsx`