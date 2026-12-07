---
title: "Build an AI Chatbot With the OpenAI API: 2026 Guide"
slug: "build-ai-chatbot-openai-api"
date: "2026-08-02T09:11:54"
updated: "2026-12-07T09:30:00+05:30"
author: "santajigade"
categories: ["artificial-intelligence"]
primaryCategory: "artificial-intelligence"
tags: ["OpenAI API", "Responses API", "Node.js", "chatbot"]
description: "Build an AI chatbot with the OpenAI API and Node.js: a Responses API server, a chat page, memory, streaming, model costs and safe deployment."
focusKeyword: "AI chatbot"
takeaways:
  - "OpenAI recommends the Responses API for new projects; Chat Completions still works, so older chatbot code does not break."
  - "Keep the API key on a server. The browser only talks to your own /chat route, which calls OpenAI."
  - "Memory comes from previous_response_id, a Conversations API object or resending history, and earlier turns are always billed as input."
  - "gpt-6-luna costs $0.10 per million input tokens and $0.50 per million output tokens, so a small support bot can run for a few dollars a month."
  - "Before launch, add per visitor rate limits, input length caps, max_output_tokens and a hashed safety_identifier."
image: "/wp-content/uploads/2026/08/AI-chatbot.webp"
imageAlt: "AI chatbot"
words: 2840
views: 70
kind: "guide"
format: "md"
---

To build an AI chatbot with the OpenAI API, you need two small pieces: a server that holds your secret API key and calls the Responses API, and a chat page that sends each message to that server. With Node.js, Express and the official `openai` package, a working version fits in about 80 lines of code.

Below is that AI chatbot built step by step, plus the parts most tutorials skip: memory across several turns, streaming replies, real cost numbers for every current model, and the safety settings you need before strangers use it. We checked every model name, price and endpoint against OpenAI's own documentation in December 2026.

If you want the bigger picture first, our guide on [what an AI agent is](/what-is-an-ai-agent/) explains how a chatbot differs from an agent that takes actions. This article is the hands on build.

## What changed for OpenAI chatbots in 2026

Most chatbot tutorials that rank today were written for models and endpoints that are now old. If you are starting now, three things have changed.

First, the endpoint. OpenAI's [migration guide](https://developers.openai.com/api/docs/guides/migrate-to-responses) says that while Chat Completions remains supported, Responses is recommended for all new projects. The same guide notes that the Assistants API was sunset on August 26, 2026, and is no longer available, so any tutorial built on assistants and threads will not run.

Second, the models. The [OpenAI models page](https://developers.openai.com/api/docs/models) now lists GPT-6.2 Astra as the flagship, GPT-6.2 Sol as the everyday model, GPT-6.1 Terra as a fast, efficient model, and GPT-6 Luna as "our most efficient model for focused, high-volume tasks." Tutorials that hard code `gpt-3.5-turbo` or `gpt-4` show code that no longer reflects the current lineup.

Third, memory. The Responses API can keep the conversation on OpenAI's side, so your server no longer has to resend a growing array of messages on every turn (although you can still do that if you prefer).

| Old tutorial pattern | What to use in 2026 |
|---|---|
| `chat.completions.create` with a `messages` array | `responses.create` with `instructions` and `input` |
| `completion.choices[0].message.content` | `response.output_text` |
| Resend the full history yourself | `previous_response_id` or a Conversations API object |
| Assistants API threads | Responses API plus Conversations (Assistants is sunset) |
| `max_tokens` | `max_output_tokens`, which also counts reasoning tokens |
| `gpt-4o-mini` as the cheap default | `gpt-6-luna` for high volume, `gpt-6.2-sol` for harder questions |

## How an OpenAI AI chatbot works

The model has no idea who your visitor is or what they asked a minute ago. Every reply is the result of one HTTPS request to `https://api.openai.com/v1/responses` that carries your API key, your instructions, the new message and (optionally) a pointer to the earlier turns.

So there is always a middle layer: the browser cannot hold the key, so it talks to your server, and your server talks to OpenAI.

![Six step flow of one AI chatbot message from the browser to a Node.js server, the OpenAI Responses API and back](/images/infographics/ig-build-ai-chatbot-openai-api-1.webp)

In the build below:

- The chat page (index.html) shows the messages, sends the visitor's text to `/chat` with `fetch()`, and remembers the last response ID.
- The server (server.js) checks the input, adds your instructions, calls `responses.create`, and returns only the reply text and the new ID.
- OpenAI generates the reply, stores the response so the next turn can point back to it, and bills you per token.

## What you need before you start

You need Node.js installed, an OpenAI account with API access, and a code editor. You do not need any machine learning knowledge.

1. Create an API key in the OpenAI dashboard and keep it somewhere private.
2. Check your usage tier. OpenAI's [rate limits guide](https://developers.openai.com/api/docs/guides/rate-limits) lists a Free tier for allowed geographies, then paid tiers called Build, Launch and Grow that unlock automatically as your total credit purchases grow (Build starts at $5 in purchases).
3. Pick a model. For a support or FAQ bot, `gpt-6-luna` is the sensible start. Move to `gpt-6.2-sol` only if answers need deeper reasoning.

## Step 1: Set up the Node.js project

Create a folder, install four packages, and add a `.env` file for the key.

```bash
mkdir ai-chatbot && cd ai-chatbot
npm init -y
npm pkg set type=module
npm install openai express express-rate-limit dotenv
mkdir public
```

Then create a file called `.env` in the same folder, add it to `.gitignore`, and never commit it:

```bash
OPENAI_API_KEY=sk-your-key-here
PORT=3000
```

The official SDK reads `OPENAI_API_KEY` from the environment by default, which is the variable name OpenAI's quickstart uses too. The `dotenv` package loads it from the `.env` file while you develop on your own machine.

## Step 2: Write the chatbot server with the Responses API

This Express server serves the chat page from `public/` and exposes one route, `POST /chat`. It sends the visitor's message to `gpt-6-luna`, passes the previous response ID so the bot remembers the conversation, and returns the reply.

```js
// server.js
import "dotenv/config";
import express from "express";
import { rateLimit } from "express-rate-limit";
import OpenAI from "openai";

const app = express();
const client = new OpenAI(); // reads OPENAI_API_KEY

app.use(express.json({ limit: "10kb" }));
app.use(express.static("public"));

// Each IP may send 30 messages per 15 minutes
app.use("/chat", rateLimit({
  windowMs: 15 * 60 * 1000,
  limit: 30,
  standardHeaders: "draft-7",
  legacyHeaders: false,
}));

const INSTRUCTIONS = `You are the help desk assistant for GreenLeaf Plants.
Answer in 3 short sentences or fewer, in plain English.
Only answer questions about plant care, orders and delivery.
If you are not sure, say so and suggest emailing help@example.com.`;

app.post("/chat", async (req, res) => {
  const { message, previousId } = req.body;

  if (typeof message !== "string" || !message.trim() || message.length > 1000) {
    return res.status(400).json({ error: "Please send 1 to 1000 characters." });
  }

  try {
    const response = await client.responses.create({
      model: "gpt-6-luna",
      instructions: INSTRUCTIONS,
      input: message.trim(),
      previous_response_id: previousId || undefined,
      reasoning: { effort: "none" },
      max_output_tokens: 400,
    });

    res.json({ reply: response.output_text, id: response.id });
  } catch (err) {
    console.error("OpenAI error:", err.status, err.message);
    res.status(500).json({ error: "The assistant is busy. Please try again." });
  }
});

app.listen(process.env.PORT || 3000, () => {
  console.log("AI chatbot running on http://localhost:" + (process.env.PORT || 3000));
});
```

Why some of these lines are there:

- `instructions` is sent on every call on purpose. OpenAI's text generation guide describes top level instructions as guidance for a single turn, so they are not carried forward when you chain with `previous_response_id`.
- `reasoning: { effort: "none" }` keeps short support answers fast. The models page lists "none" as a supported effort level for GPT-6 Luna (GPT-6.2 Sol starts at "low").
- `max_output_tokens` is, in the words of the API reference, "an upper bound for the number of tokens that can be generated for a response," including reasoning tokens. It caps both reply length and cost.
- `output_text` is a helper in the Responses SDK that joins the text output for you, so you do not dig through arrays.

## Step 3: Build the chat page

Save this as `public/index.html`. It needs no framework: plain HTML, a little CSS and `fetch()`.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>GreenLeaf help chat</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 640px; margin: 2rem auto; }
    #log { border: 1px solid #ddd; border-radius: 8px; padding: 1rem; height: 60vh; overflow-y: auto; }
    .msg { margin: 0 0 .75rem; } .user { text-align: right; } .bot { color: #1f5f1f; }
    form { display: flex; gap: .5rem; margin-top: .75rem; } input { flex: 1; padding: .6rem; }
  </style>
</head>
<body>
  <div id="log" aria-live="polite"></div>
  <form id="chat">
    <input id="text" maxlength="1000" placeholder="Ask about plant care or your order" autocomplete="off">
    <button>Send</button>
  </form>
  <script>
    const log = document.getElementById("log");
    const form = document.getElementById("chat");
    const input = document.getElementById("text");
    let previousId = sessionStorage.getItem("chatId");

    function add(cls, text) {
      const p = document.createElement("p");
      p.className = "msg " + cls;
      p.textContent = text; // textContent, never innerHTML
      log.appendChild(p);
      log.scrollTop = log.scrollHeight;
      return p;
    }

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const message = input.value.trim();
      if (!message) return;
      add("user", message);
      input.value = "";
      const thinking = add("bot", "Typing...");
      try {
        const res = await fetch("/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ message, previousId }),
        });
        const data = await res.json();
        thinking.textContent = data.reply || data.error;
        if (data.id) { previousId = data.id; sessionStorage.setItem("chatId", data.id); }
      } catch {
        thinking.textContent = "Network error. Please try again.";
      }
    });
  </script>
</body>
</html>
```

Run `node server.js`, open `http://localhost:3000`, and ask two related questions in a row ("Do snake plants need sun?" then "How often should I water it?"). If the second answer knows "it" means the snake plant, memory works.

The page writes replies with `textContent`, so a reply that contains HTML is shown as text instead of running in the page. And the input has `maxlength="1000"`, matching the server check. If you want stronger checks on the page itself, our guide to [vanilla JavaScript form validation](/vanilla-javascript-form-validation/) shows the pattern.

## Step 4: Give your AI chatbot memory

A chatbot without memory answers every message as if it were the first. OpenAI's [conversation state guide](https://developers.openai.com/api/docs/guides/conversation-state) describes three ways to fix that, and the build above uses the second.

| Memory method | How it works | Best for | Watch out for |
|---|---|---|---|
| Manual history | Keep an array of turns and send it all as `input`, often with `store: false` | Full control, no data stored at OpenAI | Your code must trim old turns; for reasoning models, keep every item in `output` |
| `previous_response_id` | Pass the last `response.id`; OpenAI links the new turn to the old ones | Simple web chats like this one | Response objects are saved for 30 days by default |
| Conversations API | Create a conversation once with `client.conversations.create()` and pass its ID as `conversation` | Chats that continue across devices or days | Conversation items are not subject to the 30 day limit, so plan deletion |

Cost catches people out here. The guide says that even when using `previous_response_id`, all previous input tokens in the chain are billed as input tokens. So turn 10 of a conversation costs more than turn 1.

For long chats, the same guide points to compaction. The Responses API can compact older context on the server with `context_management` and a `compact_threshold`, and there is a separate `/responses/compact` endpoint. For a support bot, a simpler rule also works: start a fresh conversation after about 20 turns.

## Step 5: Stream replies word by word

Waiting several seconds for a full paragraph feels slow. Streaming sends the reply as it is written, the way ChatGPT itself does.

OpenAI's streaming guide uses `stream: true` and a `for await` loop. The events that matter for a chatbot are `response.created`, `response.output_text.delta` (each new piece of text), `response.completed` and `error`.

```js
// Streaming version of the /chat route (plain text chunks)
app.post("/chat-stream", async (req, res) => {
  const { message, previousId } = req.body; // validate exactly as in /chat
  res.setHeader("Content-Type", "text/plain; charset=utf-8");

  const stream = await client.responses.create({
    model: "gpt-6-luna",
    instructions: INSTRUCTIONS,
    input: message,
    previous_response_id: previousId || undefined,
    max_output_tokens: 400,
    stream: true,
  });

  for await (const event of stream) {
    if (event.type === "response.created") res.setHeader("X-Response-Id", event.response.id);
    if (event.type === "response.output_text.delta") res.write(event.delta);
  }
  res.end();
});
```

On the page, read the body with `res.body.getReader()`, append each chunk to the bot message, and save the `X-Response-Id` header as the new `previousId`. If you are deciding how to make requests from the browser in the first place, our comparison of [Fetch API vs Axios](/fetch-api-vs-axios/) walks through the differences.

The streaming guide also warns that partial output is harder to moderate, so if your chatbot is public and open ended, weigh speed against review.

## Choose the right OpenAI model and estimate the cost

For most chatbots the model choice is a cost decision. All prices below come from the [OpenAI API pricing page](https://developers.openai.com/api/docs/pricing) (standard tier, short context of up to 272K input tokens) in December 2026.

![Price per million input and output tokens for six OpenAI models used in AI chatbots, from gpt-6-luna to gpt-6.2-astra](/images/infographics/ig-build-ai-chatbot-openai-api-2.webp)

| Model | Input per 1M tokens | Cached input | Output per 1M tokens | Good chatbot use |
|---|---|---|---|---|
| `gpt-6-luna` | $0.10 | $0.01 | $0.50 | FAQ, support and lead capture bots |
| `gpt-4o-mini` | $0.15 | $0.075 | $0.60 | Existing older bots |
| `gpt-5.4-mini` | $0.75 | $0.075 | $4.50 | Older mid range option |
| `gpt-6.1-terra` | $1.00 | $0.05 | $5.00 | Image questions, natural writing |
| `gpt-6.2-sol` | $2.00 | $0.10 | $10.00 | Product advice, multi step questions |
| `gpt-6.2-astra` | $8.00 | $0.40 | $40.00 | Hard reasoning and coding help |

Notice that `gpt-6-luna` is now cheaper than `gpt-4o-mini`, the model most 2024 and 2025 tutorials recommended as the budget pick. The models page lists a 1.05M token context window and up to 128K output tokens for both Luna and Sol, far more than any chat needs.

### A worked cost example

Say a small online shop expects 10,000 chats a month, with 6 messages from the visitor per chat. Because earlier turns are billed again on every turn, assume an average of 1,500 input tokens (instructions plus history) and 200 output tokens per turn. That is 60,000 turns a month.

| Model | Cost per turn | Monthly cost for 60,000 turns |
|---|---|---|
| `gpt-6-luna` | $0.00025 | about $15 |
| `gpt-4o-mini` | $0.000345 | about $21 |
| `gpt-6.2-sol` | $0.005 | about $300 |
| `gpt-6.2-astra` | $0.020 | about $1,200 |

These are our own estimates from the listed prices, before any cache discount. Real bills move with reply length and with reasoning tokens, which count as output. So start on Luna, measure answer quality on your real questions, and only move up if it fails.

## Make your AI chatbot safe before it goes live

Anyone who finds a public chatbot can run up your OpenAI bill. These settings come mostly from OpenAI's [safety best practices](https://developers.openai.com/api/docs/guides/safety-best-practices).

Keep the key on the server. It lives only in server environment variables, never in front end JavaScript, a public repo or a mobile app bundle. If it leaks, revoke it in the dashboard and create a new one.

Limit each visitor. OpenAI's rate limits are defined at the organization and project level, not per user. Without your own limit, one visitor hammering `/chat` can use up the quota for everyone. The `express-rate-limit` middleware in Step 2 is the minimum.

Cap input and output. The safety guide says limiting how much text a user can input helps avoid prompt injection, and limiting output tokens reduces the chance of misuse. That is exactly what the 1,000 character check and `max_output_tokens: 400` do.

Send a safety identifier. OpenAI recommends a `safety_identifier` string that uniquely identifies each user. Hash the email or username so no personal data is sent, or use a session ID for visitors who are not logged in.

```js
import { createHash } from "node:crypto";
const safetyId = createHash("sha256").update(req.sessionID || req.ip).digest("hex");
// then add to responses.create: safety_identifier: safetyId
```

Moderate and test. OpenAI's Moderation API is free to use and can screen inputs or outputs. The safety guide also recommends red teaming your bot with inputs designed to break it, and having a human review outputs wherever possible.

Handle errors. The rate limits guide says each official SDK automatically retries eligible 429 and 503 responses. For your own retries, use exponential backoff with random jitter and respect the `Retry-After` header.

## Deploy the chatbot

Any host that runs Node.js works: a VPS, a platform that deploys from GitHub, or a serverless function if you turn the Express route into a handler. The steps are the same on each.

1. Push the code to a private repository with `.env` listed in `.gitignore`.
2. Add `OPENAI_API_KEY` as an environment variable in the host's dashboard.
3. Serve the site over HTTPS and point your domain at it.
4. Set a monthly budget and usage alerts in the OpenAI dashboard.
5. Pin the model in code. OpenAI's text generation guide recommends pinning production apps to specific model snapshots and running evals when you upgrade, because behaviour can change between versions.
6. Log errors, not conversations, unless your privacy policy says you store chats.

To put the bot on an existing website, load the chat page in a small fixed position panel or an iframe, and keep the server on the same domain so you do not need CORS at all.

## Launch checklist for your AI chatbot

Run through this list before you share the link:

- [ ] API key only on the server, `.env` in `.gitignore`
- [ ] Responses API with a current model such as `gpt-6-luna`
- [ ] Clear `instructions`: role, tone, length, topics allowed, what to do when unsure
- [ ] Memory tested over at least 3 related questions
- [ ] Input limited to about 1,000 characters on the page and on the server
- [ ] `max_output_tokens` set
- [ ] Per IP rate limit on `/chat`
- [ ] Hashed `safety_identifier` sent with each request
- [ ] Replies shown with `textContent`, not `innerHTML`
- [ ] Friendly error message when OpenAI is busy
- [ ] Monthly budget alert set in the OpenAI dashboard
- [ ] 20 real customer questions tested, including a few designed to trick the bot

Good instructions often matter more for answer quality than a bigger model. Our [prompt engineering guide](/prompt-engineering-marketing-professionals/) covers how to write a role, rules and examples that keep a bot on topic.

## Common mistakes when building an OpenAI chatbot

- Calling OpenAI from the browser. Anyone can open developer tools and copy the key. Even tutorials that do this say it is only for local testing.
- Copying a 2023 tutorial. `openai.ChatCompletion.create`, `Configuration` and `OpenAIApi` belong to old SDK versions, and Assistants API code no longer runs at all.
- Forgetting that history costs money. Every earlier turn is billed again as input, so long chats get more expensive per message.
- Using `innerHTML` for replies. A reply can contain HTML or a script tag. Write text, not markup.
- No output cap. Without `max_output_tokens`, one odd question can produce a very long, very expensive answer.
- Picking the flagship by default. For FAQ style bots, Astra costs 80 times more per input token than Luna for answers your visitors will not notice.
- No plan for "I don't know". Tell the bot what to say when it is unsure, or it may guess.

The same server pattern works for other AI features too. Our [AI image generator with Node.js](/ai-image-generator-using-api/) tutorial uses the same backend proxy idea for images.

## FAQ about building an AI chatbot with the OpenAI API

### Can I build my own chatbot with the ChatGPT API?

Yes. "ChatGPT API" is the everyday name people use for the OpenAI API, and this guide is exactly that build: your own chat page and your own instructions, with OpenAI's models answering behind it. You pay per token on the API platform.

### Is the OpenAI API free to use?

Not in general. You pay per million tokens at the rates on OpenAI's pricing page. The usage tiers table lists a Free tier with a $100 monthly usage limit in allowed geographies, and paid tiers start after $5 in credit purchases.

### Should I use the Responses API or Chat Completions?

Use Responses for anything new. OpenAI recommends it for all new projects and says it gave a 40% to 80% improvement in cache utilization compared with Chat Completions in internal tests. Chat Completions is still supported, so existing bots can move one flow at a time.

### Which OpenAI model is best for a chatbot?

For most support, FAQ and lead capture bots, `gpt-6-luna`, which OpenAI describes as its most efficient model for high volume tasks. Use `gpt-6.2-sol` when questions need more reasoning, and keep `gpt-6.2-astra` for hard technical help.

### How do I make my chatbot remember the conversation?

Pass the previous `response.id` as `previous_response_id`, create a conversation with the Conversations API, or resend the history yourself. The model has no memory between requests without one of these.

### How much does it cost to run an AI chatbot with the OpenAI API?

It depends on traffic and message length. In our example, 60,000 chat turns a month cost about $15 on `gpt-6-luna` and about $300 on `gpt-6.2-sol`. Set `max_output_tokens` and a budget alert to keep costs predictable.

### Do I need to know Python or machine learning?

No. The model is already trained, so you only need basic web skills. This guide uses JavaScript and Node.js; OpenAI also has official SDKs for Python and other languages, and the server pattern is the same for any AI provider.
