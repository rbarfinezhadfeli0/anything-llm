# Documentation: frontend/src/pages/Admin/AgentBuilder/nodes/StartNode/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/Admin/AgentBuilder/nodes/StartNode/index.jsx`
- **Size**: 3002 characters, 73 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import React from "react";
import { Plus, X } from "@phosphor-icons/react";

export default function StartNode({
  config,
  onConfigChange,
  onDeleteVariable,
}) {
  const handleDeleteVariable = (index, variableName) => {
    // First clean up references, then delete the variable
    onDeleteVariable(variableName);
    const newVars = config.variables.filter((_, i) => i !== index);
    onConfigChange({ variables: newVars });
  };

  return (
    <div className="space-y-4">
      <h3 className="text-sm font-medium text-theme-text-primary">Variables</h3>
      {config.variables.map((variable, index) => (
        <div key={index} className="flex gap-2">
          <input
            type="text"
            placeholder="Variable name"
            value={variable.name}
            onChange={(e) => {
              const newVars = [...config.variables];
              newVars[index].name = e.target.value;
              onConfigChange({ variables: newVars });
            }}
            className="flex-1 border-none bg-theme-settings-input-bg text-theme-text-primary placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none p-2.5"
            autoComplete="off"
            spellCheck={false}
          />
          <input
            type="text"
            placeholder="Initial value"
            value={variable.value}
            onChange={(e) => {
              const newVars = [...config.variables];
              newVars[index].value = e.target.value;
              onConfigChange({ variables: newVars });
            }}
            className="flex-1 border-none bg-theme-settings-input-bg text-theme-text-primary placeholder:text-theme-settings-input-placeholder text-sm rounded-lg focus:outline-primary-button active:outline-primary-button outline-none p-2.5"
            autoComplete="off"
            spellCheck={false}
          />
          {config.variables.length > 1 && (
            <button
              onClick={() => handleDeleteVariable(index, variable.name)}
              className="p-2.5 rounded-lg border-none bg-theme-settings-input-bg text-theme-text-primary hover:text-red-500 hover:border-red-500/20 hover:bg-red-500/10 transition-colors duration-300"
              title="Delete variable"
            >
              <X className="w-4 h-4" />
            </button>
          )}
          {index === config.variables.length - 1 && (
            <button
              onClick={() => {
                const newVars = [...config.variables, { name: "", value: "" }];
                onConfigChange({ variables: newVars });
              }}
              className="p-2.5 rounded-lg border-none bg-theme-settings-input-bg text-theme-text-primary hover:bg-theme-action-menu-item-hover transition-colors duration-300"
              title="Add variable"
            >
              <Plus className="w-4 h-4" />
            </button>
          )}
        </div>
      ))}
    </div>
  );
}

```

## High-Level Overview

**Purpose**: React component or JavaScript module
**Dependencies**: 2 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `StartNode`
Defined at character position 92

### Function: `handleDeleteVariable`
Defined at character position 168


## Examples and Usage

**Exported members**: StartNode

Example usage:
```javascript
import { StartNode } from './index';
// Use StartNode here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `react`
- `@phosphor-icons/react`

## Tests and Validation

- Test file: `frontend/src/pages/Admin/AgentBuilder/nodes/StartNode/index.jsx`
- Test file: `frontend/src/pages/Admin/AgentBuilder/nodes/StartNode/index.jsx`