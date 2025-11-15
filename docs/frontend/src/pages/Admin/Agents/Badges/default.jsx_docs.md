# Documentation: frontend/src/pages/Admin/Agents/Badges/default.jsx

## File Metadata

- **Path**: `frontend/src/pages/Admin/Agents/Badges/default.jsx`
- **Size**: 616 characters, 18 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
export function DefaultBadge({ title }) {
  return (
    <>
      <span
        className="w-fit"
        data-tooltip-id="default-skill"
        data-tooltip-content="This skill is enabled by default and cannot be turned off."
      >
        <div className="flex items-center gap-x-1 w-fit rounded-full bg-[#F4FFD0]/10 light:bg-blue-100 px-2.5 py-0.5 text-sm font-medium text-sky-400 light:text-theme-text-secondary shadow-sm cursor-pointer">
          <div className="text-[#F4FFD0] light:text-blue-600 text-[12px] leading-[15px]">
            Default
          </div>
        </div>
      </span>
    </>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript file
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `DefaultBadge`
Defined at character position 7


## Examples and Usage

**Exported members**: DefaultBadge

Example usage:
```javascript
import { DefaultBadge } from './default';
// Use DefaultBadge here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/pages/Admin/Agents/Badges/default.jsx`
- Test file: `frontend/src/pages/Admin/Agents/Badges/default.jsx`