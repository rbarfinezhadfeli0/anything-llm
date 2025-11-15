# Documentation: frontend/src/components/EditingChatBubble/index.jsx

## File Metadata

- **Path**: `frontend/src/components/EditingChatBubble/index.jsx`
- **Size**: 2508 characters, 77 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React, { useState } from "react";
import { X } from "@phosphor-icons/react";
import { useTranslation } from "react-i18next";
import renderMarkdown from "@/utils/chat/markdown";
import DOMPurify from "@/utils/chat/purify";

export default function EditingChatBubble({
  message,
  index,
  type,
  handleMessageChange,
  removeMessage,
}) {
  const [isEditing, setIsEditing] = useState(false);
  const [tempMessage, setTempMessage] = useState(message[type]);
  const isUser = type === "user";
  const { t } = useTranslation();

  return (
    <div>
      <p
        className={`text-xs text-white light:text-black/80 ${isUser ? "text-right" : ""}`}
      >
        {isUser
          ? t("common.user")
          : t("customization.items.welcome-messages.assistant")}
      </p>
      <div
        className={`relative flex w-full mt-2 items-start ${
          isUser ? "justify-end" : "justify-start"
        }`}
      >
        <button
          className={`transition-all duration-300 absolute z-10 text-white rounded-full hover:bg-neutral-700 light:hover:invert hover:border-white border-transparent border shadow-lg ${
            isUser ? "right-0 mr-2" : "ml-2"
          }`}
          style={{ top: "6px", [isUser ? "right" : "left"]: "290px" }}
          onClick={() => removeMessage(index)}
        >
          <X className="m-0.5" size={20} />
        </button>
        <div
          className={`p-2 max-w-full md:w-[290px] text-black rounded-[8px] ${
            isUser ? "bg-[#41444C] text-white" : "bg-[#2E3036] text-white"
          }
        }`}
          onDoubleClick={() => setIsEditing(true)}
        >
          {isEditing ? (
            <input
              value={tempMessage}
              onChange={(e) => setTempMessage(e.target.value)}
              onBlur={() => {
                handleMessageChange(index, type, tempMessage);
                setIsEditing(false);
              }}
              autoFocus
              className={`w-full light:text-white ${
                isUser ? "bg-[#41444C] text-white" : "bg-[#2E3036] text-white"
              }`}
            />
          ) : (
            tempMessage && (
              <div
                className="markdown font-[500] md:font-semibold text-sm md:text-base break-words light:invert"
                dangerouslySetInnerHTML={{
                  __html: DOMPurify.sanitize(renderMarkdown(tempMessage)),
                }}
              />
            )
          )}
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

### Function: `EditingChatBubble`
Defined at character position 245


## Examples and Usage

**Exported members**: EditingChatBubble

Example usage:
```javascript
import { EditingChatBubble } from './index';
// Use EditingChatBubble here
```


## Performance and Security Notes

⚠️ **XSS Risk**: Potential security concern detected

## Related Files

- `react`
- `@phosphor-icons/react`
- `react-i18next`
- `@/utils/chat/markdown`
- `@/utils/chat/purify`

## Tests and Validation

- Test file: `frontend/src/components/EditingChatBubble/index.jsx`
- Test file: `frontend/src/components/EditingChatBubble/index.jsx`