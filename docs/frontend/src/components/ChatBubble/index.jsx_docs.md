# Documentation: frontend/src/components/ChatBubble/index.jsx

## File Metadata

- **Path**: `frontend/src/components/ChatBubble/index.jsx`
- **Size**: 988 characters, 32 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React from "react";
import UserIcon from "../UserIcon";
import { userFromStorage } from "@/utils/request";
import renderMarkdown from "@/utils/chat/markdown";
import DOMPurify from "@/utils/chat/purify";

export default function ChatBubble({ message, type, popMsg }) {
  const isUser = type === "user";

  return (
    <div
      className={`flex justify-center items-end w-full bg-theme-bg-secondary`}
    >
      <div className={`py-8 px-4 w-full flex gap-x-5 md:max-w-[80%] flex-col`}>
        <div className="flex gap-x-5">
          <UserIcon
            user={{ uid: isUser ? userFromStorage()?.username : "system" }}
            role={type}
          />

          <div
            className={`markdown whitespace-pre-line text-white font-normal text-sm md:text-sm flex flex-col gap-y-1 mt-2`}
            dangerouslySetInnerHTML={{
              __html: DOMPurify.sanitize(renderMarkdown(message)),
            }}
          />
        </div>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 5 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `ChatBubble`
Defined at character position 227


## Examples and Usage

**Exported members**: ChatBubble

Example usage:
```javascript
import { ChatBubble } from './index';
// Use ChatBubble here
```


## Performance and Security Notes

⚠️ **XSS Risk**: Potential security concern detected

## Related Files

- `react`
- `../UserIcon`
- `@/utils/request`
- `@/utils/chat/markdown`
- `@/utils/chat/purify`

## Tests and Validation

- Test file: `frontend/src/components/ChatBubble/index.jsx`
- Test file: `frontend/src/components/ChatBubble/index.jsx`