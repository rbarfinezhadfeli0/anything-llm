# Documentation: frontend/src/components/WorkspaceChat/ChatContainer/ChatHistory/HistoricalMessage/Actions/TTSButton/index.jsx

## File Metadata

- **Path**: `frontend/src/components/WorkspaceChat/ChatContainer/ChatHistory/HistoricalMessage/Actions/TTSButton/index.jsx`
- **Size**: 789 characters, 27 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useTTSProvider } from "@/components/contexts/TTSProvider";
import NativeTTSMessage from "./native";
import AsyncTTSMessage from "./asyncTts";
import PiperTTSMessage from "./piperTTS";

export default function TTSMessage({ slug, chatId, message }) {
  const { settings, provider, loading } = useTTSProvider();
  if (!chatId || loading) return null;

  switch (provider) {
    case "openai":
    case "generic-openai":
    case "elevenlabs":
      return <AsyncTTSMessage chatId={chatId} slug={slug} />;
    case "piper_local":
      return (
        <PiperTTSMessage
          chatId={chatId}
          voiceId={settings?.TTSPiperTTSVoiceModel}
          message={message}
        />
      );
    default:
      return <NativeTTSMessage chatId={chatId} message={message} />;
  }
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 4 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `TTSMessage`
Defined at character position 209


## Examples and Usage

**Exported members**: TTSMessage

Example usage:
```javascript
import { TTSMessage } from './index';
// Use TTSMessage here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/components/contexts/TTSProvider`
- `./native`
- `./asyncTts`
- `./piperTTS`

## Tests and Validation

- Test file: `frontend/src/components/WorkspaceChat/ChatContainer/ChatHistory/HistoricalMessage/Actions/TTSButton/index.jsx`
- Test file: `frontend/src/components/WorkspaceChat/ChatContainer/ChatHistory/HistoricalMessage/Actions/TTSButton/index.jsx`