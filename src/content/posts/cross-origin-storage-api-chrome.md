---
title: "Cross-Origin Storage API: Chrome's Plan to Share Big Files"
slug: "cross-origin-storage-api-chrome"
date: "2026-11-15T18:35:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "javascript"
tags: ["Chrome", "web performance", "JavaScript", "browser AI"]
description: "The Cross-Origin Storage API proposal lets sites share large files like AI models and Wasm by hash. How it works, its status and what web teams should do."
focusKeyword: "cross-origin storage api"
takeaways:
  - "Chrome introduced the Cross-Origin Storage API proposal on November 10, 2026, as an early stage WICG proposal, not a shipped standard."
  - "Files are stored and found by their cryptographic hash, so one copy of a large file can be reused across sites."
  - "Main use cases are browser AI models, Wasm modules, shared libraries, game engines and large web fonts."
  - "A Hugging Face test showed a 177 MB Whisper model download duplicated on a second origin without shared storage."
  - "You can test it today with a polyfill extension, but production sites should keep normal caching as the default."
image: "/images/covers/cross-origin-storage-api-chrome.webp"
imageAlt: "Cross-Origin Storage API proposal in Chrome"
updated: "2026-12-10T13:15:00+05:30"
format: "md"
---

The Cross-Origin Storage API is a browser proposal that would let different websites share one stored copy of a large file, such as an AI model or a WebAssembly module. Thomas Steiner of the Chrome team introduced it on the [Chrome for Developers blog](https://developer.chrome.com/blog/introducing-cross-origin-storage?hl=en) on November 10, 2026, and Search Engine Roundtable picked the post up in its November 13 daily recap.

It is not shipping in Chrome. It is worth understanding anyway if you build AI features into web pages, because it tries to solve a cost that grows with every model you add: first time visitors downloading files they already have from another site.

![Cross-Origin Storage API at a glance: status, how it works and main use cases](/images/infographics/ig-cross-origin-storage-api-chrome-1.webp)

## Partitioned caches made big files expensive

Browsers partition their cache by site, a change made to close privacy holes in a shared cache. The side effect is duplication. If two websites use the same 100 MB model, a visitor downloads and stores it twice.

Large files are becoming normal on the web, which makes that duplication costly. The Chrome post names AI models such as Gemma or Llama variants as a major motivation, along with Wasm modules from tools like Flutter, shared JavaScript libraries, game engine runtimes such as Godot and Unity, and large icon or emoji fonts.

A June 2026 [Hugging Face guest post](https://huggingface.co/blog/cross-origin-storage) puts numbers on it. Loading the Whisper tiny.en model on a second origin duplicated 177 MB of download and storage. The ONNX Runtime Wasm file it relies on is 4,733 kB, and two different models depend on it, so shared storage would keep one copy instead of several.

The polyfill extension shows what that sharing looks like in practice.

<figure class="src-visual"><img src="/images/source/cross-origin-storage-api-chrome-1.webp" alt="A resource seen in the Cross-Origin Storage extension, shared between two origins"><figcaption>Image: <a href="https://huggingface.co/blog/cross-origin-storage" rel="nofollow noopener" target="_blank">Hugging Face</a></figcaption></figure>

## How the Cross-Origin Storage API finds files by hash

The proposal's core idea is content addressing. A page does not ask for a file by URL. It asks for it by its cryptographic hash, such as a SHA-256 value. If the browser already holds a file with that hash and the page is allowed to see it, the page gets it with no network request.

The [WICG draft specification](https://wicg.github.io/cross-origin-storage/), dated November 3, 2026, defines a single entry point: `navigator.crossOriginStorage.getFileHandle(hash, options)`. The hash carries an algorithm and a lowercase hex value, and SHA-1 is rejected. With `create: true` a page can write a new file, and the browser checks that the bytes match the hash before saving it.

That check matters for sharing between unrelated sites: as we read it, a file saved under a hash has to be the file that hash describes. The Chrome post also lists planned integrations for HTML attributes, a CSS function, JavaScript import attributes and a `fetch()` request option, which would let pages use the store without calling the API directly.

This is also why it is not just the HTTP cache with the walls taken down:

| HTTP cache today | Cross-Origin Storage |
| --- | --- |
| Each site downloads its own copy of a model | A file stored once can be reused by permitted sites |
| Files requested by URL | Files requested by hash |
| Cache partitioned per site | Sharing limited to named origins or popular public files |

## Can a shared store avoid the old tracking problem?

This is where the proposal will be judged, since shared storage could reveal which sites a person has visited. The spec answers in layers.

Global sharing, to every site, only works for hashes on a Public Hash List, an allowlist based on popularity. A widely used file says little about any one visitor. Everything else is limited to same site origins or a list of named origins, and a file server can restrict which origins may be named.

On top of that, browsers may randomly hide global results so probing becomes unreliable, and entries do not store the source URL. Access is controlled by a `cross-origin-storage` Permissions Policy feature that defaults to the same origin. No user permission prompt is defined, and users should be able to view and delete entries in browser settings.

Whether those layers are enough is the question reviewers will test. Our reading is that random hiding involves a trade off: the more often results are hidden, the less of the speed gain is left.

## What it changes for web teams, and what it does not

![What web teams should do now about the Cross-Origin Storage API](/images/infographics/ig-cross-origin-storage-api-chrome-2.webp)

There is no direct SEO effect. Faster loads of big AI or Wasm files across sites would help user experience, but the API is not a ranking signal. Big downloads do hurt loading and responsiveness, though, so track [Core Web Vitals in 2026](/core-web-vitals-2026/) on any page that loads a model.

Our advice is to prepare without depending on it. List every file over a few megabytes your pages load, such as models, Wasm and fonts; those are the candidates if the API ships. The Chrome post says a polyfill extension is available for Chrome, Firefox and Safari, which is fine for a staging site but not for real visitors. If you run browser AI, the Hugging Face post shows an experimental Transformers.js flag, `env.experimental_useCrossOriginStorage = true`, that falls back to the normal Cache API when the API is missing.

Meanwhile, ordinary cache headers still do most of the work. Our guide to [browser caching for speed and SEO](/browser-caching-explained-website-speed-seo/) covers them. Heavy model loading also blocks the main thread, so pair it with [JavaScript Web Workers](/javascript-web-workers/), and if your team is new to models, start with [large language models explained](/large-language-models-explained/).

## A long road from proposal to Chrome

For now the proposal has an Intent to Prototype, and Mozilla and WebKit have only been asked for standards positions. A W3C TAG design review is underway and cross browser tests are in progress. The spec editors are Thomas Steiner and François Beaufort of Google and Christian Liebel of Thinktecture.

Interest is real but cautious. The Chrome post lists experimental, typically opt in, work from Emscripten, Flutter, Transformers.js, WebLLM, wllama, Nuxt.js, a Prompt API polyfill and Prebid.js. None of that guarantees the API ships as written, so expect method names to change. The answers from Mozilla and WebKit, and the TAG review, will say more about its future than any Chrome blog post.
