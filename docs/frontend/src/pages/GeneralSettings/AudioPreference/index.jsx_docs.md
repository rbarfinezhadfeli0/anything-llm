# Documentation: frontend/src/pages/GeneralSettings/AudioPreference/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/GeneralSettings/AudioPreference/index.jsx`
- **Size**: 1579 characters, 46 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React, { useEffect, useState, useRef } from "react";
import { isMobile } from "react-device-detect";
import Sidebar from "@/components/SettingsSidebar";
import System from "@/models/system";
import PreLoader from "@/components/Preloader";
import SpeechToTextProvider from "./stt";
import TextToSpeechProvider from "./tts";

export default function AudioPreference() {
  const [settings, setSettings] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchKeys() {
      const _settings = await System.keys();
      setSettings(_settings);
      setLoading(false);
    }
    fetchKeys();
  }, []);

  return (
    <div className="w-screen h-screen overflow-hidden bg-theme-bg-container flex">
      <Sidebar />
      {loading ? (
        <div
          style={{ height: isMobile ? "100%" : "calc(100% - 32px)" }}
          className="relative md:ml-[2px] md:mr-[16px] md:my-[16px] md:rounded-[16px] bg-theme-bg-secondary w-full h-full overflow-y-scroll p-4 md:p-0"
        >
          <div className="w-full h-full flex justify-center items-center">
            <PreLoader />
          </div>
        </div>
      ) : (
        <div
          style={{ height: isMobile ? "100%" : "calc(100% - 32px)" }}
          className="relative md:ml-[2px] md:mr-[16px] md:my-[16px] md:rounded-[16px] bg-theme-bg-secondary w-full h-full overflow-y-scroll p-4 md:p-0"
        >
          <SpeechToTextProvider settings={settings} />
          <TextToSpeechProvider settings={settings} />
        </div>
      )}
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 7 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `AudioPreference`
Defined at character position 346

### Function: `fetchKeys`
Defined at character position 498


## Examples and Usage

**Exported members**: AudioPreference

Example usage:
```javascript
import { AudioPreference } from './index';
// Use AudioPreference here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `react-device-detect`
- `@/components/SettingsSidebar`
- `@/models/system`
- `@/components/Preloader`
- `./stt`
- `./tts`

## Tests and Validation

- Test file: `frontend/src/pages/GeneralSettings/AudioPreference/index.jsx`
- Test file: `frontend/src/pages/GeneralSettings/AudioPreference/index.jsx`