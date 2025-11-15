# Documentation: server/utils/TextToSpeech/index.js

## File Metadata

- **Path**: `server/utils/TextToSpeech/index.js`
- **Size**: 578 characters, 19 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
function getTTSProvider() {
  const provider = process.env.TTS_PROVIDER || "openai";
  switch (provider) {
    case "openai":
      const { OpenAiTTS } = require("./openAi");
      return new OpenAiTTS();
    case "elevenlabs":
      const { ElevenLabsTTS } = require("./elevenLabs");
      return new ElevenLabsTTS();
    case "generic-openai":
      const { GenericOpenAiTTS } = require("./openAiGeneric");
      return new GenericOpenAiTTS();
    default:
      throw new Error("ENV: No TTS_PROVIDER value found in environment!");
  }
}

module.exports = { getTTSProvider };

```

## High-Level Overview

**Purpose**: CommonJS module

## Detailed Walkthrough

### Function: `getTTSProvider`
Defined at character position 0


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/TextToSpeech/index.js`
- Test file: `server/utils/TextToSpeech/index.js`
- Test file: `server/utils/TextToSpeech/index.js`