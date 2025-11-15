# Documentation: frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/index.jsx

## File Metadata

- **Path**: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/index.jsx`
- **Size**: 2712 characters, 79 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useEffect, useRef, useState } from "react";
import SlashCommandIcon from "./icons/SlashCommandIcon";
import { Tooltip } from "react-tooltip";
import ResetCommand from "./reset";
import EndAgentSession from "./endAgentSession";
import SlashPresets from "./SlashPresets";
import { useTranslation } from "react-i18next";
import { useSlashCommandKeyboardNavigation } from "@/hooks/useSlashCommandKeyboardNavigation";

export default function SlashCommandsButton({ showing, setShowSlashCommand }) {
  const { t } = useTranslation();
  return (
    <div
      id="slash-cmd-btn"
      data-tooltip-id="tooltip-slash-cmd-btn"
      data-tooltip-content={t("chat_window.slash")}
      onClick={() => setShowSlashCommand(!showing)}
      className={`flex justify-center items-center cursor-pointer ${
        showing ? "!opacity-100" : ""
      }`}
    >
      <SlashCommandIcon
        color="var(--theme-sidebar-footer-icon-fill)"
        className={`w-[20px] h-[20px] pointer-events-none opacity-60 hover:opacity-100 light:opacity-100 light:hover:opacity-60`}
      />
      <Tooltip
        id="tooltip-slash-cmd-btn"
        place="top"
        delayShow={300}
        className="tooltip !text-xs z-99"
      />
    </div>
  );
}

export function SlashCommands({ showing, setShowing, sendCommand, promptRef }) {
  const cmdRef = useRef(null);
  useSlashCommandKeyboardNavigation({ showing });

  useEffect(() => {
    function listenForOutsideClick() {
      if (!showing || !cmdRef.current) return false;
      document.addEventListener("click", closeIfOutside);
    }
    listenForOutsideClick();
  }, [showing, cmdRef.current]);

  const closeIfOutside = ({ target }) => {
    if (target.id === "slash-cmd-btn") return;
    const isOutside = !cmdRef?.current?.contains(target);
    if (!isOutside) return;
    setShowing(false);
  };

  return (
    <div hidden={!showing}>
      <div className="w-full flex justify-center absolute bottom-[130px] md:bottom-[150px] left-0 z-10 px-4">
        <div
          ref={cmdRef}
          className="w-[600px] bg-theme-action-menu-bg rounded-2xl flex shadow flex-col justify-start items-start gap-2.5 p-2 overflow-y-auto max-h-[300px] no-scroll"
        >
          <ResetCommand sendCommand={sendCommand} setShowing={setShowing} />
          <EndAgentSession sendCommand={sendCommand} setShowing={setShowing} />
          <SlashPresets
            sendCommand={sendCommand}
            setShowing={setShowing}
            promptRef={promptRef}
          />
        </div>
      </div>
    </div>
  );
}

export function useSlashCommands() {
  const [showSlashCommand, setShowSlashCommand] = useState(false);
  return { showSlashCommand, setShowSlashCommand };
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 8 import statements
**Exports**: 3 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `SlashCommandsButton`
Defined at character position 438

### Function: `SlashCommands`
Defined at character position 1243

### Function: `listenForOutsideClick`
Defined at character position 1423

### Function: `closeIfOutside`
Defined at character position 1640

### Function: `useSlashCommands`
Defined at character position 2561


## Examples and Usage

**Exported members**: SlashCommandsButton, SlashCommands, useSlashCommands

Example usage:
```javascript
import { SlashCommandsButton } from './index';
// Use SlashCommandsButton here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `./icons/SlashCommandIcon`
- `react-tooltip`
- `./reset`
- `./endAgentSession`
- `./SlashPresets`
- `react-i18next`
- `@/hooks/useSlashCommandKeyboardNavigation`

## Tests and Validation

- Test file: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/index.jsx`
- Test file: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/index.jsx`