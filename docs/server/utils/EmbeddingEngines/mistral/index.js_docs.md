# Documentation: server/utils/EmbeddingEngines/mistral/index.js

## File Metadata

- **Path**: `server/utils/EmbeddingEngines/mistral/index.js`
- **Size**: 1190 characters, 44 lines
- **Extension**: `.js`
- **Type**: Text file

## Original Source

```js
class MistralEmbedder {
  constructor() {
    if (!process.env.MISTRAL_API_KEY)
      throw new Error("No Mistral API key was set.");

    const { OpenAI: OpenAIApi } = require("openai");
    this.openai = new OpenAIApi({
      baseURL: "https://api.mistral.ai/v1",
      apiKey: process.env.MISTRAL_API_KEY ?? null,
    });
    this.model = process.env.EMBEDDING_MODEL_PREF || "mistral-embed";
  }

  async embedTextInput(textInput) {
    try {
      const response = await this.openai.embeddings.create({
        model: this.model,
        input: textInput,
      });
      return response?.data[0]?.embedding || [];
    } catch (error) {
      console.error("Failed to get embedding from Mistral.", error.message);
      return [];
    }
  }

  async embedChunks(textChunks = []) {
    try {
      const response = await this.openai.embeddings.create({
        model: this.model,
        input: textChunks,
      });
      return response?.data?.map((emb) => emb.embedding) || [];
    } catch (error) {
      console.error("Failed to get embeddings from Mistral.", error.message);
      return new Array(textChunks.length).fill([]);
    }
  }
}

module.exports = {
  MistralEmbedder,
};

```

## High-Level Overview

**Purpose**: CommonJS module
**Classes**: MistralEmbedder

## Detailed Walkthrough

### Class: `MistralEmbedder`
Defined at character position 0


## Examples and Usage

No explicit usage examples found in this file.

## Performance and Security Notes

No specific security or performance concerns detected.

## Related Files

No explicit file references found.

## Tests and Validation

- Test file: `server/utils/EmbeddingEngines/mistral/index.js`
- Test file: `server/utils/EmbeddingEngines/mistral/index.js`
- Test file: `server/utils/EmbeddingEngines/mistral/index.js`