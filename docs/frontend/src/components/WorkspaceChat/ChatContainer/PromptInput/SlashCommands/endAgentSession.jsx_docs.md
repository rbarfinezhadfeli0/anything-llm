# Documentation: frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/endAgentSession.jsx

## File Metadata

- **Path**: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/endAgentSession.jsx`
- **Size**: 872 characters, 26 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useIsAgentSessionActive } from "@/utils/chat/agent";

export default function EndAgentSession({ setShowing, sendCommand }) {
  const isActiveAgentSession = useIsAgentSessionActive();
  if (!isActiveAgentSession) return null;

  return (
    <button
      type="button"
      data-slash-command="/exit"
      onClick={() => {
        setShowing(false);
        sendCommand({ text: "/exit", autoSubmit: true });
      }}
      className="border-none w-full hover:cursor-pointer hover:bg-theme-action-menu-item-hover px-2 py-2 rounded-xl flex flex-col justify-start"
    >
      <div className="w-full flex-col text-left flex pointer-events-none">
        <div className="text-white text-sm font-bold">/exit</div>
        <div className="text-white text-opacity-60 text-sm">
          Halt the current agent session.
        </div>
      </div>
    </button>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 1 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `EndAgentSession`
Defined at character position 78


## Examples and Usage

**Exported members**: EndAgentSession

Example usage:
```javascript
import { EndAgentSession } from './endAgentSession';
// Use EndAgentSession here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/utils/chat/agent`

## Tests and Validation

- Test file: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/endAgentSession.jsx`
- Test file: `frontend/src/components/WorkspaceChat/ChatContainer/PromptInput/SlashCommands/endAgentSession.jsx`