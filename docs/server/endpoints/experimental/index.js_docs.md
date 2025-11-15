# Documentation: server/endpoints/experimental/index.js

## File Metadata

- **Path**: `server/endpoints/experimental/index.js`
- **Size**: 522 characters, 13 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const { liveSyncEndpoints } = require("./liveSync");
const { importedAgentPluginEndpoints } = require("./imported-agent-plugins");

// All endpoints here are not stable and can move around - have breaking changes
// or are opt-in features that are not fully released.
// When a feature is promoted it should be removed from here and added to the appropriate scope.
function experimentalEndpoints(router) {
  liveSyncEndpoints(router);
  importedAgentPluginEndpoints(router);
}

module.exports = { experimentalEndpoints };

```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

### Function: `experimentalEndpoints`
Defined at character position 365


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/endpoints/experimental/index.js`
- Test file: `server/endpoints/experimental/index.js`
- Test file: `server/endpoints/experimental/index.js`