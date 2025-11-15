# Documentation: server/utils/middleware/featureFlagEnabled.js

## File Metadata

- **Path**: `server/utils/middleware/featureFlagEnabled.js`
- **Size**: 672 characters, 25 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const { SystemSettings } = require("../../models/systemSettings");

// Explicitly check that a specific feature flag is enabled.
// This should match the key in the SystemSetting label.
function featureFlagEnabled(featureFlagKey = null) {
  return async (_, response, next) => {
    if (!featureFlagKey) return response.sendStatus(401).end();

    const flagValue = (
      await SystemSettings.get({ label: String(featureFlagKey) })
    )?.value;
    if (!flagValue) return response.sendStatus(401).end();

    if (flagValue === "enabled") {
      next();
      return;
    }

    return response.sendStatus(401).end();
  };
}
module.exports = {
  featureFlagEnabled,
};

```

## High-Level Overview

**Purpose**: CommonJS module
**Functions**: 1 function(s) defined

## Detailed Walkthrough

### Function: `featureFlagEnabled`
Defined at character position 186


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/middleware/featureFlagEnabled.js`
- Test file: `server/utils/middleware/featureFlagEnabled.js`
- Test file: `server/utils/middleware/featureFlagEnabled.js`