# Documentation: collector/utils/WhisperProviders/OpenAiWhisper.js

## File Metadata

- **Path**: `collector/utils/WhisperProviders/OpenAiWhisper.js`
- **Size**: 1194 characters, 50 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
const fs = require("fs");

class OpenAiWhisper {
  constructor({ options }) {
    const { OpenAI: OpenAIApi } = require("openai");
    if (!options.openAiKey) throw new Error("No OpenAI API key was set.");

    this.openai = new OpenAIApi({
      apiKey: options.openAiKey,
    });
    this.model = "whisper-1";
    this.temperature = 0;
    this.#log("Initialized.");
  }

  #log(text, ...args) {
    console.log(`\x1b[32m[OpenAiWhisper]\x1b[0m ${text}`, ...args);
  }

  async processFile(fullFilePath) {
    return await this.openai.audio.transcriptions
      .create({
        file: fs.createReadStream(fullFilePath),
        model: this.model,
        temperature: this.temperature,
      })
      .then((response) => {
        if (!response) {
          return {
            content: "",
            error: "No content was able to be transcribed.",
          };
        }

        return { content: response.text, error: null };
      })
      .catch((error) => {
        this.#log(
          `Could not get any response from openai whisper`,
          error.message
        );
        return { content: "", error: error.message };
      });
  }
}

module.exports = {
  OpenAiWhisper,
};

```

## High-Level Overview

**Purpose**: CommonJS module
**Classes**: OpenAiWhisper

## Detailed Walkthrough

### Class: `OpenAiWhisper`
Defined at character position 27


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `collector/utils/WhisperProviders/OpenAiWhisper.js`
- Test file: `collector/utils/WhisperProviders/OpenAiWhisper.js`
- Test file: `collector/utils/WhisperProviders/OpenAiWhisper.js`