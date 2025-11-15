# Documentation: server/utils/agents/aibitat/error.js

## File Metadata

- **Path**: `server/utils/agents/aibitat/error.js`
- **Size**: 335 characters, 19 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
class AIbitatError extends Error {}

class APIError extends AIbitatError {
  constructor(message) {
    super(message);
  }
}

/**
 * The error when the AI provider returns an error that should be treated as something
 * that should be retried.
 */
class RetryError extends APIError {}

module.exports = {
  APIError,
  RetryError,
};

```

## High-Level Overview

**Purpose**: CommonJS module
**Classes**: AIbitatError, APIError, RetryError

## Detailed Walkthrough

### Class: `AIbitatError` (extends `Error`)
Defined at character position 0

### Class: `APIError` (extends `AIbitatError`)
Defined at character position 37

### Class: `RetryError` (extends `APIError`)
Defined at character position 249


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/agents/aibitat/error.js`
- Test file: `server/utils/agents/aibitat/error.js`
- Test file: `server/utils/agents/aibitat/error.js`