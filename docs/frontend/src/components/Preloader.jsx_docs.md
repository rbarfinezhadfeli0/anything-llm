# Documentation: frontend/src/components/Preloader.jsx

## File Metadata

- **Path**: `frontend/src/components/Preloader.jsx`
- **Size**: 574 characters, 19 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
export default function PreLoader({ size = "16" }) {
  return (
    <div
      className={`h-${size} w-${size} animate-spin rounded-full border-4 border-solid border-primary border-t-transparent`}
    ></div>
  );
}

export function FullScreenLoader() {
  return (
    <div
      id="preloader"
      className="fixed left-0 top-0 z-999999 flex h-screen w-screen items-center justify-center bg-theme-bg-primary"
    >
      <div className="h-16 w-16 animate-spin rounded-full border-4 border-solid border-[var(--theme-loader)] border-t-transparent"></div>
    </div>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Exports**: 2 export statements

## Detailed Walkthrough

### Function: `PreLoader`
Defined at character position 15

### Function: `FullScreenLoader`
Defined at character position 224


## Examples and Usage

**Exported members**: PreLoader, FullScreenLoader

Example usage:
```javascript
import { PreLoader } from './Preloader';
// Use PreLoader here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/components/Preloader.jsx`
- Test file: `frontend/src/components/Preloader.jsx`