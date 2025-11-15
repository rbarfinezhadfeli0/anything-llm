# Documentation: frontend/src/pages/Main/Home/Resources/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/Main/Home/Resources/index.jsx`
- **Size**: 1619 characters, 49 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import paths from "@/utils/paths";
import { ArrowCircleUpRight } from "@phosphor-icons/react";
import { useTranslation } from "react-i18next";
import { KEYBOARD_SHORTCUTS_HELP_EVENT } from "@/utils/keyboardShortcuts";

export default function Resources() {
  const { t } = useTranslation();
  const showKeyboardShortcuts = () => {
    window.dispatchEvent(
      new CustomEvent(KEYBOARD_SHORTCUTS_HELP_EVENT, { detail: { show: true } })
    );
  };

  return (
    <div>
      <h1 className="text-theme-home-text uppercase text-sm font-semibold mb-4">
        {t("main-page.resources.title")}
      </h1>
      <div className="flex gap-x-6">
        <a
          target="_blank"
          rel="noopener noreferrer "
          href={paths.docs()}
          className="text-theme-home-text text-sm flex items-center gap-x-2 hover:opacity-70"
        >
          {t("main-page.resources.links.docs")}
          <ArrowCircleUpRight weight="fill" size={16} />
        </a>
        <a
          href={paths.github()}
          target="_blank"
          rel="noopener noreferrer"
          className="text-theme-home-text text-sm flex items-center gap-x-2 hover:opacity-70"
        >
          {t("main-page.resources.links.star")}
          <ArrowCircleUpRight weight="fill" size={16} />
        </a>
        <button
          onClick={showKeyboardShortcuts}
          className="text-theme-home-text text-sm flex items-center gap-x-2 hover:opacity-70"
        >
          {t("main-page.resources.keyboardShortcuts")}
          <ArrowCircleUpRight weight="fill" size={16} />
        </button>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 4 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `Resources`
Defined at character position 234

### Function: `showKeyboardShortcuts`
Defined at character position 293


## Examples and Usage

**Exported members**: Resources

Example usage:
```javascript
import { Resources } from './index';
// Use Resources here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/utils/paths`
- `@phosphor-icons/react`
- `react-i18next`
- `@/utils/keyboardShortcuts`

## Tests and Validation

- Test file: `frontend/src/pages/Main/Home/Resources/index.jsx`
- Test file: `frontend/src/pages/Main/Home/Resources/index.jsx`