# Documentation: frontend/src/pages/GeneralSettings/Settings/components/MessageDirection/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/GeneralSettings/Settings/components/MessageDirection/index.jsx`
- **Size**: 2416 characters, 70 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { useChatMessageAlignment } from "@/hooks/useChatMessageAlignment";
import { Tooltip } from "react-tooltip";
import { useTranslation } from "react-i18next";

export function MessageDirection() {
  const { t } = useTranslation();
  const { msgDirection, setMsgDirection } = useChatMessageAlignment();

  return (
    <div className="flex flex-col gap-y-0.5 my-4">
      <p className="text-sm leading-6 font-semibold text-white">
        {t("customization.items.chat-message-alignment.title")}
      </p>
      <p className="text-xs text-white/60">
        {t("customization.items.chat-message-alignment.description")}
      </p>
      <div className="flex flex-row flex-wrap gap-x-4 pt-1 gap-y-4 md:gap-y-0">
        <ItemDirection
          active={msgDirection === "left"}
          reverse={false}
          msg="User and AI messages are aligned to the left (default)"
          onSelect={() => {
            setMsgDirection("left");
          }}
        />
        <ItemDirection
          active={msgDirection === "left_right"}
          reverse={true}
          msg="User and AI messages are distributed left and right alternating each message"
          onSelect={() => {
            setMsgDirection("left_right");
          }}
        />
      </div>
      <Tooltip
        id="alignment-choice-item"
        place="top"
        delayShow={300}
        className="tooltip !text-xs z-99"
      />
    </div>
  );
}

function ItemDirection({ active, reverse, onSelect, msg }) {
  return (
    <button
      data-tooltip-id="alignment-choice-item"
      data-tooltip-content={msg}
      type="button"
      className={`flex:1 p-4 bg-transparent hover:light:bg-gray-100 hover:bg-gray-700/20 rounded-xl border w-[250px] ${active ? "border-primary-button" : " border-theme-sidebar-border"}`}
      onClick={onSelect}
    >
      <div className="space-y-4">
        {Array.from({ length: 3 }).map((_, index) => (
          <div
            key={index}
            className={`flex items-center justify-end gap-2 ${reverse && index % 2 === 0 ? "flex-row-reverse" : ""}`}
          >
            <div
              className={`w-4 h-4 rounded-full ${index % 2 === 0 ? "bg-primary-button" : "bg-white light:bg-black"} flex-shrink-0`}
            />
            <div className="bg-gray-600 light:bg-gray-200 rounded-2xl px-4 py-2 h-[20px] w-full" />
          </div>
        ))}
      </div>
    </button>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript file
**Dependencies**: 3 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `MessageDirection`
Defined at character position 172

### Function: `ItemDirection`
Defined at character position 1429


## Examples and Usage

**Exported members**: MessageDirection

Example usage:
```javascript
import { MessageDirection } from './index';
// Use MessageDirection here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@/hooks/useChatMessageAlignment`
- `react-tooltip`
- `react-i18next`

## Tests and Validation

- Test file: `frontend/src/pages/GeneralSettings/Settings/components/MessageDirection/index.jsx`
- Test file: `frontend/src/pages/GeneralSettings/Settings/components/MessageDirection/index.jsx`