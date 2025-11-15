# Documentation: server/utils/chats/commands/reset.js

## File Metadata

- **Path**: `server/utils/chats/commands/reset.js`
- **Size**: 692 characters, 33 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const { WorkspaceChats } = require("../../../models/workspaceChats");

async function resetMemory(
  workspace,
  _message,
  msgUUID,
  user = null,
  thread = null
) {
  // If thread is present we are wanting to reset this specific thread. Not the whole workspace.
  thread
    ? await WorkspaceChats.markThreadHistoryInvalid(
        workspace.id,
        user,
        thread.id
      )
    : await WorkspaceChats.markHistoryInvalid(workspace.id, user);

  return {
    uuid: msgUUID,
    type: "textResponse",
    textResponse: "Workspace chat memory was reset!",
    sources: [],
    close: true,
    error: false,
    action: "reset_chat",
  };
}

module.exports = {
  resetMemory,
};

```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

### Function: `resetMemory`
Defined at character position 71


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/chats/commands/reset.js`
- Test file: `server/utils/chats/commands/reset.js`
- Test file: `server/utils/chats/commands/reset.js`