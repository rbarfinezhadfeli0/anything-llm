# Documentation: frontend/src/pages/GeneralSettings/CommunityHub/Trending/HubItems/HubItemCard/index.jsx

## File Metadata

- **Path**: `frontend/src/pages/GeneralSettings/CommunityHub/Trending/HubItems/HubItemCard/index.jsx`
- **Size**: 661 characters, 21 lines
- **Extension**: `.jsx`
- **Type**: Text file

## Original Source

```jsx
import GenericHubCard from "./generic";
import SystemPromptHubCard from "./systemPrompt";
import SlashCommandHubCard from "./slashCommand";
import AgentSkillHubCard from "./agentSkill";
import AgentFlowHubCard from "./agentFlow";

export default function HubItemCard({ type, item }) {
  switch (type) {
    case "systemPrompts":
      return <SystemPromptHubCard item={item} />;
    case "slashCommands":
      return <SlashCommandHubCard item={item} />;
    case "agentSkills":
      return <AgentSkillHubCard item={item} />;
    case "agentFlows":
      return <AgentFlowHubCard item={item} />;
    default:
      return <GenericHubCard item={item} />;
  }
}

```

## High-Level Overview

**Purpose**: JavaScript/TypeScript module with default export
**Dependencies**: 5 import statements
**Exports**: 1 export statements

## Detailed Walkthrough

### Function: `HubItemCard`
Defined at character position 246


## Examples and Usage

**Exported members**: HubItemCard

Example usage:
```javascript
import { HubItemCard } from './index';
// Use HubItemCard here
```


## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

- `./generic`
- `./systemPrompt`
- `./slashCommand`
- `./agentSkill`
- `./agentFlow`

## Tests and Validation

- Test file: `frontend/src/pages/GeneralSettings/CommunityHub/Trending/HubItems/HubItemCard/index.jsx`
- Test file: `frontend/src/pages/GeneralSettings/CommunityHub/Trending/HubItems/HubItemCard/index.jsx`