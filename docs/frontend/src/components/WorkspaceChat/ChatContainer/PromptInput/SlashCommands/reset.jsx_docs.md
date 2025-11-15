# Documentation: frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/reset.jsx

## File Metadata

- **Path**: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/reset.jsx`
- **Size**: 1050 characters, 30 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useIsAgentSessionActive } from "@/utils/chat/agent";
import { useTranslation } from "react-i18next";

export default function ResetCommand({ setShowing, sendCommand }) {
  const { t } = useTranslation();
  const isActiveAgentSession = useIsAgentSessionActive();
  if (isActiveAgentSession) return null; // cannot reset during active agent chat

  return (
    <button
      type="button"
      data-slash-command="/reset"
      onClick={() => {
        setShowing(false);
        sendCommand({ text: "/reset", autoSubmit: true });
      }}
      className="border-none w-full hover:cursor-pointer hover:bg-theme-action-menu-item-hover px-2 py-2 rounded-xl flex flex-col justify-start"
    >
      <div className="w-full flex-col text-left flex pointer-events-none">
        <div className="text-white text-sm font-bold">
          {t("chat_window.slash_reset")}
        </div>
        <div className="text-white text-opacity-60 text-sm">
          {t("chat_window.preset_reset_description")}
        </div>
      </div>
    </button>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 2 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `ResetCommand`
Defined at character position 126


## Examples and Usage

**Exported members**: ResetCommand

Example usage:
```javascript
import { ResetCommand } from './reset';
// Use ResetCommand here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/utils/chat/agent`
- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/reset.jsx`
- Test file: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/reset.jsx`