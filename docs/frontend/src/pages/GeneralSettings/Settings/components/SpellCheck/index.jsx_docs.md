# Documentation: frontend/src/pages/GeneralSettings/Settings/components/SpellCheck/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/GeneralSettings/Settings/components/SpellCheck/index.jsx`
- **Size**: 1942 characters, 51 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React, { useState, useEffect } from "react";
import Appearance from "@/models/appearance";
import { useTranslation } from "react-i18next";

export default function SpellCheck() {
  const { t } = useTranslation();
  const [saving, setSaving] = useState(false);
  const [enableSpellCheck, setEnableSpellCheck] = useState(
    Appearance.get("enableSpellCheck")
  );

  const handleChange = async (e) => {
    const newValue = e.target.checked;
    setEnableSpellCheck(newValue);
    setSaving(true);
    try {
      Appearance.set("enableSpellCheck", newValue);
    } catch (error) {
      console.error("Failed to update appearance settings:", error);
      setEnableSpellCheck(!newValue);
    }
    setSaving(false);
  };

  return (
    <div className="flex flex-col gap-y-0.5 my-4">
      <p className="text-sm leading-6 font-semibold text-white">
        {t("customization.chat.spellcheck.title")}
      </p>
      <p className="text-xs text-white/60">
        {t("customization.chat.spellcheck.description")}
      </p>
      <div className="flex items-center gap-x-4">
        <label className="relative inline-flex cursor-pointer items-center">
          <input
            id="spellcheck"
            type="checkbox"
            name="spellcheck"
            value="yes"
            checked={enableSpellCheck}
            onChange={handleChange}
            disabled={saving}
            className="peer sr-only"
          />
          <div className="pointer-events-none peer h-6 w-11 rounded-full bg-[#CFCFD0] after:absolute after:left-[2px] after:top-[2px] after:h-5 after:w-5 after:rounded-full after:shadow-xl after:border-none after:bg-white after:box-shadow-md after:transition-all after:content-[''] peer-checked:bg-[#32D583] peer-checked:after:translate-x-full peer-checked:after:border-white peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-transparent"></div>
        </label>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 3 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `SpellCheck`
Defined at character position 162

### Function: `handleChange`
Defined at character position 374


## Examples and Usage

**Exported members**: SpellCheck

Example usage:
```javascript
import { SpellCheck } from './index';
// Use SpellCheck here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@/models/appearance`
- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/pages/GeneralSettings/Settings/components/SpellCheck/index.jsx`
- Test file: `frontend/src/pages/GeneralSettings/Settings/components/SpellCheck/index.jsx`