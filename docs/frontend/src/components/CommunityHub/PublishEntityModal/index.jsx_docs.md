# Documentation: frontend/src/components/CommunityHub/PublishEntityModal/index.jsx

## File Metadata

- **Path**: `frontend/src/components/CommunityHub/PublishEntityModal/index.jsx`
- **Size**: 1711 characters, 50 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import { X } from "@phosphor-icons/react";
import { useCommunityHubAuth } from "@/hooks/useCommunityHubAuth";
import UnauthenticatedHubModal from "@/components/CommunityHub/UnauthenticatedHubModal";
import SystemPrompts from "./SystemPrompts";
import ModalWrapper from "@/components/ModalWrapper";
import AgentFlows from "./AgentFlows";
import SlashCommands from "./SlashCommands";

export default function PublishEntityModal({
  show,
  onClose,
  entityType,
  entity,
}) {
  const { isAuthenticated, loading } = useCommunityHubAuth();
  if (!show || loading) return null;
  if (!isAuthenticated)
    return <UnauthenticatedHubModal show={show} onClose={onClose} />;

  const renderEntityForm = () => {
    switch (entityType) {
      case "system-prompt":
        return <SystemPrompts entity={entity} />;
      case "agent-flow":
        return <AgentFlows entity={entity} />;
      case "slash-command":
        return <SlashCommands entity={entity} />;
      default:
        return null;
    }
  };

  return (
    <ModalWrapper isOpen={show}>
      <div className="relative max-w-[900px] bg-theme-bg-primary rounded-lg shadow border border-theme-modal-border">
        <div className="relative p-6">
          <button
            onClick={onClose}
            type="button"
            className="absolute top-4 right-4 transition-all duration-300 bg-transparent rounded-lg text-sm p-1 inline-flex items-center hover:bg-theme-modal-border hover:border-theme-modal-border hover:border-opacity-50 border-transparent border"
          >
            <X size={18} weight="bold" className="text-white" />
          </button>
        </div>
        {renderEntityForm()}
      </div>
    </ModalWrapper>
  );
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 7 import statements
**Exports**: 1 export statements
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `PublishEntityModal`
Defined at character position 398

### Function: `renderEntityForm`
Defined at character position 672


## Examples and Usage

**Exported members**: PublishEntityModal

Example usage:
```javascript
import { PublishEntityModal } from './index';
// Use PublishEntityModal here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `@phosphor-icons/react`
- `@/hooks/useCommunityHubAuth`
- `@/components/CommunityHub/UnauthenticatedHubModal`
- `./SystemPrompts`
- `@/components/ModalWrapper`
- `./AgentFlows`
- `./SlashCommands`

## Tests and Validation

- Test file: `frontend/src/components/CommunityHub/PublishEntityModal/index.jsx`
- Test file: `frontend/src/components/CommunityHub/PublishEntityModal/index.jsx`