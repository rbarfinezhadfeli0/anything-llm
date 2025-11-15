# Documentation: server/utils/agents/aibitat/plugins/file-history.js

## File Metadata

- **Path**: `server/utils/agents/aibitat/plugins/file-history.js`
- **Size**: 857 characters, 38 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const fs = require("fs");
const path = require("path");

/**
 * Plugin to save chat history to a json file
 */
const fileHistory = {
  name: "file-history-plugin",
  startupConfig: {
    params: {},
  },
  plugin: function ({
    filename = `history/chat-history-${new Date().toISOString()}.json`,
  } = {}) {
    return {
      name: this.name,
      setup(aibitat) {
        const folderPath = path.dirname(filename);
        // get path from filename
        if (folderPath) {
          fs.mkdirSync(folderPath, { recursive: true });
        }

        aibitat.onMessage(() => {
          const content = JSON.stringify(aibitat.chats, null, 2);
          fs.writeFile(filename, content, (err) => {
            if (err) {
              console.error(err);
            }
          });
        });
      },
    };
  },
};

module.exports = { fileHistory };

```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

Detailed structural analysis not available for this file type.

## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/agents/aibitat/plugins/file-history.js`
- Test file: `server/utils/agents/aibitat/plugins/file-history.js`
- Test file: `server/utils/agents/aibitat/plugins/file-history.js`