# Is Ollama running locally?

**Stack Afterdark · Local AI checklist** · [Download the one-page PDF](./Ollama-local-checklist.pdf?raw=1)

A terminal can send a request to a cloud model. To find out where a prompt runs, check the whole path from your app to the server and model. Use harmless test text and a model you already have.

## 01  Identify the server and model

Check which server your app and CLI target. A loopback address may point to a proxy. On the intended server, compare these two views.

```sh
ollama list
ollama ps
```

- `ollama list` shows the model inventory on that server. A model name alone cannot establish where a request ran.
- `ollama ps` shows what is loaded in memory at that moment. After a permitted test, check the model tag and processor column while it is loaded. CPU, GPU and split placement describe memory use.

An empty table tells you nothing about the route taken by an earlier prompt.

## 02  Check cloud routing

Inspect the selected provider, model tag, server URL, web tools and fallback settings. Never share credentials. A signed-in app can use cloud models without a separate API key.

For an authorised local-only setup, Ollama documents `OLLAMA_NO_CLOUD=1` or the setting `"disable_ollama_cloud": true` in `~/.ollama/server.json`. Changes take effect after a restart. The log entry `Ollama cloud disabled: true` confirms the setting for that server. It covers Ollama cloud models and web search. Other apps and extensions can still use the network.

## 03  Observe one request

With permission, use an approved network monitor from before the prompt until the reply finishes. Include the client, server, helpers and any proxy or VM. Loopback traffic is expected. A quiet monitor only covers the traffic it can see.

## 04  Check the timing

If available, record token counts and evaluation time. Compare identical models and settings on the same hardware. Speed alone cannot locate the computation.

## 05  Test offline when safe

Only in a controlled environment where you can safely isolate internet access, keep the required local services reachable. Try a fresh prompt with a unique detail, such as “Write a limerick about a blue bicycle numbered 718.” Change the number each time. Skip this step if it would disrupt other services.

A new response supports local execution for that tested path. A failure can have several causes. Neither outcome guarantees how future prompts, uploads or web searches will be handled.

[Ollama CLI](https://docs.ollama.com/cli) · [Local FAQ](https://docs.ollama.com/faq) · [Cloud models](https://docs.ollama.com/cloud) · [Generation metrics](https://docs.ollama.com/api/generate) · [List models](https://docs.ollama.com/api/tags) · [Loaded models](https://docs.ollama.com/api/ps)
