# Documentation: server/utils/TextToSpeech/openAi/index.js

## File Metadata

- **Path**: `server/utils/TextToSpeech/openAi/index.js`
- **Size**: 685 characters, 30 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
class OpenAiTTS {
  constructor() {
    if (!process.env.TTS_OPEN_AI_KEY)
      throw new Error("No OpenAI API key was set.");
    const { OpenAI: OpenAIApi } = require("openai");
    this.openai = new OpenAIApi({
      apiKey: process.env.TTS_OPEN_AI_KEY,
    });
    this.voice = process.env.TTS_OPEN_AI_VOICE_MODEL ?? "alloy";
  }

  async ttsBuffer(textInput) {
    try {
      const result = await this.openai.audio.speech.create({
        model: "tts-1",
        voice: this.voice,
        input: textInput,
      });
      return Buffer.from(await result.arrayBuffer());
    } catch (e) {
      console.error(e);
    }
    return null;
  }
}

module.exports = {
  OpenAiTTS,
};

```

## High-Level Overview

**Purpose**: CommonJS module
**Classes**: OpenAiTTS

## Detailed Walkthrough

### Class: `OpenAiTTS`
Defined at character position 0


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/TextToSpeech/openAi/index.js`
- Test file: `server/utils/TextToSpeech/openAi/index.js`
- Test file: `server/utils/TextToSpeech/openAi/index.js`