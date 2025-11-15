# Documentation: frontend/src/components/SettingsButton/index.jsx

## File Metadata

- **Path**: `frontend/src/components/SettingsButton/index.jsx`
- **Size**: 1489 characters, 50 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import useUser from "@/hooks/useUser";
import paths from "@/utils/paths";
import { ArrowUUpLeft, Wrench } from "@phosphor-icons/react";
import { Link } from "react-router-dom";
import { useMatch } from "react-router-dom";

export default function SettingsButton() {
  const isInSettings = !!useMatch("/settings/*");
  const { user } = useUser();

  if (user && user?.role === "default") return null;

  if (isInSettings)
    return (
      <div className="flex w-fit">
        <Link
          to={paths.home()}
          className="transition-all duration-300 p-2 rounded-full bg-theme-sidebar-footer-icon hover:bg-theme-sidebar-footer-icon-hover"
          aria-label="Home"
          data-tooltip-id="footer-item"
          data-tooltip-content="Back to workspaces"
        >
          <ArrowUUpLeft
            className="h-5 w-5"
            weight="fill"
            color="var(--theme-sidebar-footer-icon-fill)"
          />
        </Link>
      </div>
    );

  return (
    <div className="flex w-fit">
      <Link
        to={paths.settings.interface()}
        className="transition-all duration-300 p-2 rounded-full bg-theme-sidebar-footer-icon hover:bg-theme-sidebar-footer-icon-hover"
        aria-label="Settings"
        data-tooltip-id="footer-item"
        data-tooltip-content="Open settings"
      >
        <Wrench
          className="h-5 w-5"
          weight="fill"
          color="var(--theme-sidebar-footer-icon-fill)"
        />
      </Link>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 5 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `SettingsButton`
Defined at character position 238


## Examples and Usage

**Exported members**: SettingsButton

Example usage:
```javascript
import { SettingsButton } from './index';
// Use SettingsButton here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/hooks/useUser`
- `@/utils/paths`
- `@phosphor-icons/react`
- `react-router-dom`
- `react-router-dom`

## Tests and Validation

- Test file: `frontend/src/components/SettingsButton/index.jsx`
- Test file: `frontend/src/components/SettingsButton/index.jsx`