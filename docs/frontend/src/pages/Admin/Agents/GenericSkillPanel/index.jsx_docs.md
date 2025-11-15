# Documentation: frontend/src/pages/Admin/Agents/GenericSkillPanel/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/Admin/Agents/GenericSkillPanel/index.jsx`
- **Size**: 1894 characters, 53 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React from "react";

export default function GenericSkillPanel({
  title,
  description,
  skill,
  toggleSkill,
  enabled = false,
  disabled = false,
  image,
  icon,
}) {
  return (
    <div className="p-2">
      <div className="flex flex-col gap-y-[18px] max-w-[500px]">
        <div className="flex items-center gap-x-2">
          {icon &&
            React.createElement(icon, {
              size: 24,
              color: "var(--theme-text-primary)",
              weight: "bold",
            })}
          <label
            htmlFor="name"
            className="text-theme-text-primary text-md font-bold"
          >
            {title}
          </label>
          <label
            className={`border-none relative inline-flex items-center ml-auto ${
              disabled ? "cursor-not-allowed" : "cursor-pointer"
            }`}
          >
            <input
              type="checkbox"
              disabled={disabled}
              className="peer sr-only"
              checked={enabled}
              onChange={() => toggleSkill(skill)}
            />
            <div className="peer-disabled:opacity-50 pointer-events-none peer h-6 w-11 rounded-full bg-[#CFCFD0] after:absolute after:left-[2px] after:top-[2px] after:h-5 after:w-5 after:rounded-full after:shadow-xl after:border-none after:bg-white after:box-shadow-md after:transition-all after:content-[''] peer-checked:bg-[#32D583] peer-checked:after:translate-x-full peer-checked:after:border-white peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-transparent"></div>
            <span className="ml-3 text-sm font-medium"></span>
          </label>
        </div>
        <img src={image} alt={title} className="w-full rounded-md" />
        <p className="text-theme-text-secondary text-opacity-60 text-xs font-medium py-1.5">
          {description}
        </p>
      </div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 1 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `GenericSkillPanel`
Defined at character position 43


## Examples and Usage

**Exported members**: GenericSkillPanel

Example usage:
```javascript
import { GenericSkillPanel } from './index';
// Use GenericSkillPanel here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`

## Tests and Validation

- Test file: `frontend/src/pages/Admin/Agents/GenericSkillPanel/index.jsx`
- Test file: `frontend/src/pages/Admin/Agents/GenericSkillPanel/index.jsx`