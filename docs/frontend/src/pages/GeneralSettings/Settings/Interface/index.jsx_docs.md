# Documentation: frontend/src/pages/GeneralSettings/Settings/Interface/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/GeneralSettings/Settings/Interface/index.jsx`
- **Size**: 1521 characters, 37 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import Sidebar from "@/components/SettingsSidebar";
import { isMobile } from "react-device-detect";
import { useTranslation } from "react-i18next";
import LanguagePreference from "../components/LanguagePreference";
import ThemePreference from "../components/ThemePreference";
import { MessageDirection } from "../components/MessageDirection";

export default function InterfaceSettings() {
  const { t } = useTranslation();

  return (
    <div className="w-screen h-screen overflow-hidden bg-theme-bg-container flex">
      <Sidebar />
      <div
        style={{ height: isMobile ? "100%" : "calc(100% - 32px)" }}
        className="relative md:ml-[2px] md:mr-[16px] md:my-[16px] md:rounded-[16px] bg-theme-bg-secondary w-full h-full overflow-y-scroll p-4 md:p-0"
      >
        <div className="flex flex-col w-full px-1 md:pl-6 md:pr-[86px] md:py-6 py-16">
          <div className="w-full flex flex-col gap-y-1 pb-6 border-white light:border-theme-sidebar-border border-b-2 border-opacity-10">
            <div className="items-center">
              <p className="text-lg leading-6 font-bold text-white">
                {t("customization.interface.title")}
              </p>
            </div>
            <p className="text-xs leading-[18px] font-base text-white text-opacity-60">
              {t("customization.interface.description")}
            </p>
          </div>
          <ThemePreference />
          <LanguagePreference />
          <MessageDirection />
        </div>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 6 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `InterfaceSettings`
Defined at character position 359


## Examples and Usage

**Exported members**: InterfaceSettings

Example usage:
```javascript
import { InterfaceSettings } from './index';
// Use InterfaceSettings here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/components/SettingsSidebar`
- `react-device-detect`
- `react-i18next`
- `../components/LanguagePreference`
- `../components/ThemePreference`
- `../components/MessageDirection`

## Tests and Validation

- Test file: `frontend/src/pages/GeneralSettings/Settings/Interface/index.jsx`
- Test file: `frontend/src/pages/GeneralSettings/Settings/Interface/index.jsx`