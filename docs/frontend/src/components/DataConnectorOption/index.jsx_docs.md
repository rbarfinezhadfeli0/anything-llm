# Documentation: frontend/src/components/DataConnectorOption/index.jsx

## File Metadata

- **Path**: `frontend/src/components/DataConnectorOption/index.jsx`
- **Size**: 1114 characters, 26 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
export default function DataConnectorOption({ slug }) {
  if (!DATA_CONNECTORS.hasOwnProperty(slug)) return null;
  const { path, image, name, description, link } = DATA_CONNECTORS[slug];

  return (
    <a href={path}>
      <label className="transition-all duration-300 inline-flex flex-col h-full w-60 cursor-pointer items-start justify-between rounded-2xl bg-preference-gradient border-2 border-transparent shadow-md px-5 py-4 text-white hover:bg-selected-preference-gradient hover:border-white/60 peer-checked:border-white peer-checked:border-opacity-90 peer-checked:bg-selected-preference-gradient">
        <div className="flex items-center">
          <img src={image} alt={name} className="h-10 w-10 rounded" />
          <div className="ml-4 text-sm font-semibold">{name}</div>
        </div>
        <div className="mt-2 text-xs font-base text-white tracking-wide">
          {description}
        </div>
        <a
          href={link}
          target="_blank"
          className="mt-2 text-xs text-white font-medium underline"
        >
          {link}
        </a>
      </label>
    </a>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `DataConnectorOption`
Defined at character position 15


## Examples and Usage

**Exported members**: DataConnectorOption

Example usage:
```javascript
import { DataConnectorOption } from './index';
// Use DataConnectorOption here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `frontend/src/components/DataConnectorOption/index.jsx`
- Test file: `frontend/src/components/DataConnectorOption/index.jsx`