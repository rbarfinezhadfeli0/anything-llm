# Documentation: server/jobs/helpers/index.js

## File Metadata

- **Path**: `server/jobs/helpers/index.js`
- **Size**: 980 characters, 30 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const path = require('node:path');
const fs = require('node:fs');
const { parentPort } = require('node:worker_threads');
const documentsPath =
  process.env.NODE_ENV === "development"
    ? path.resolve(__dirname, `../../storage/documents`)
    : path.resolve(process.env.STORAGE_DIR, `documents`);

function log(stringContent = '') {
  if (parentPort) parentPort.postMessage(`\x1b[33m[${process.pid}]\x1b[0m: ${stringContent}`); // running as worker
  else process.send(`\x1b[33m[${process.ppid}:${process.pid}]\x1b[0m: ${stringContent}`); // running as child_process
}

function conclude() {
  if (parentPort) parentPort.postMessage('done');
  else process.exit(0);
}

function updateSourceDocument(docPath = null, jsonContent = {}) {
  const destinationFilePath = path.resolve(documentsPath, docPath);
  fs.writeFileSync(destinationFilePath, JSON.stringify(jsonContent, null, 4), {
    encoding: "utf-8",
  });
}

module.exports = {
  log,
  conclude,
  updateSourceDocument,
}
```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

### Function: `log`
Defined at character position 300

### Function: `conclude`
Defined at character position 572

### Function: `updateSourceDocument`
Defined at character position 671


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/jobs/helpers/index.js`
- Test file: `server/jobs/helpers/index.js`
- Test file: `server/jobs/helpers/index.js`