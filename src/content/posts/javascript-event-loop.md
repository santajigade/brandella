---
title: "JavaScript Event Loop Explained in Small Code Experiments"
slug: "javascript-event-loop"
date: "2026-08-27T12:11:30"
updated: "2027-01-01T18:30:00+05:30"
author: "santajigade"
categories: ["development", "javascript"]
primaryCategory: "javascript"
description: "The javascript event loop explained through small experiments you can run: guess the output, see tasks vs microtasks, and learn why slow tags hurt INP."
focusKeyword: "javascript event loop"
takeaways:
  - "JavaScript runs each task to completion on one call stack. A click handler, a timer or a tag waits until the current task finishes."
  - "Promise callbacks are microtasks. The loop runs the oldest task, then every microtask, then may render, then picks the next task."
  - "A setTimeout delay is a minimum. In our test a 50ms timer fired at 379ms because a synchronous loop held the call stack."
  - "INP counts clicks, taps and key presses. A long task adds input delay, and a good score is 200 ms or less at the 75th percentile."
  - "Keep tasks short: update the UI first, then yield with setTimeout or requestAnimationFrame plus setTimeout, and debounce scroll driven scripts."
image: "/wp-content/uploads/2026/08/javascript-event-loop.webp"
imageAlt: "javascript event loop"
words: 2127
views: 53
kind: "guide"
format: "md"
---

The JavaScript event loop is how a single threaded language handles clicks, timers and network replies: it takes one job from a queue, runs it to the end, and only then looks at the next one. Everything else about it follows from that rule, including why a promise beats a zero delay timer, why a heavy tag freezes a page and why INP gets worse.

You can read the model in a spec, but it sticks better if you guess first. So this guide is a set of small experiments. Read each snippet, decide what prints first, then check the answer.

## The rule under every experiment: run to completion

MDN's page on the [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model) describes each agent (think of it as a thread) as having three parts: a heap for objects, a stack for the function calls running now, and a job queue, which is the event loop itself. The queue is generally first in, first out.

The important phrase on that page is "run to completion". Each job is processed completely before any other job starts. While one is running, nothing can interrupt it. Not a click handler, not a scroll listener, not a timer that was meant to fire 50 milliseconds ago.

MDN also spells out the cost. A job that takes too long blocks clicks and scrolling, and the browser may warn that a script is taking too long to run. Its advice is to keep jobs short and, where you can, split one job into several.

The same page adds one refinement: HTML splits jobs into tasks and microtasks, and the microtask queue is drained before the next task runs. The experiments below test that sentence four ways.

## Experiment 1: a zero delay timer against a promise

The first snippet logs two lines directly, schedules a `setTimeout` with a delay of zero, and attaches a callback to a promise that is already resolved.

```js
// order_demo.js
console.log('1: sync - script start');

setTimeout(() => {
  console.log('4: macrotask - setTimeout callback');
}, 0);

Promise.resolve().then(() => {
  console.log('3: microtask - promise.then callback');
});

console.log('2: sync - script end');
```

Reading top to bottom, you might expect the timer to print second. It asked for zero milliseconds, after all.

![Terminal output from running order_demo.js: the two synchronous logs print first, then the promise microtask, then the zero delay setTimeout callback last](/images/infographics/ig-javascript-event-loop-output-1.webp)

*Real output from order_demo.js, captured when we first published this guide.*

Both synchronous lines run first, because the script itself is the task that is running. When it finishes, the loop drains the microtask queue, so the promise callback prints. Only then does the loop pick the next task, which is the timer callback.

MDN's [microtask guide](https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/Microtask_guide) gives the same order for its own example: main program, then microtask, then timeout callback. It also lists what creates tasks (running a script, a user click, `setTimeout` and `setInterval` callbacks) and what uses microtasks (promises and `MutationObserver`).

A zero delay isn't really zero, either. MDN's [setTimeout reference](https://developer.mozilla.org/en-US/docs/Web/API/Window/setTimeout#reasons_for_delays_longer_than_specified) lists the reasons a timer can fire later than asked. Browsers clamp the delay to a small positive minimum, and the callback still waits for the stack to clear and the microtask queue to drain.

## Experiment 2: a microtask that queues another microtask

Now the promise callback schedules a second microtask with `queueMicrotask()`. The timer was scheduled first. Which prints first, `A` or `C`?

```js
setTimeout(() => console.log('A: timeout'), 0);

Promise.resolve().then(() => {
  console.log('B: first microtask');
  queueMicrotask(() => console.log('C: microtask queued by a microtask'));
});

console.log('D: sync');
```

The output:

```text
D: sync
B: first microtask
C: microtask queued by a microtask
A: timeout
```

`C` did not exist when the script finished, yet it still ran before the timer. MDN's microtask guide explains why: microtasks queued by other microtasks run before the next task. The loop keeps draining until the microtask queue is empty.

That is useful, and it is also a trap. If each microtask queues another, the queue never empties and the next task never runs, so clicks, timers and rendering all wait. MDN's advice is to use microtasks only when no other solution works.

## Experiment 3: two timers, with a promise inside the first

This one checks when microtasks run in the middle of a page's life, not only at the end of the main script.

```js
setTimeout(() => {
  console.log('1: first timeout');
  Promise.resolve().then(() => console.log('2: microtask from the first timeout'));
}, 0);

setTimeout(() => console.log('3: second timeout'), 0);
```

The output:

```text
1: first timeout
2: microtask from the first timeout
3: second timeout
```

Each timer callback is its own task. When the first one finishes, the microtask it created runs straight away, before the second timer gets a turn. The microtask guide puts it this way: a microtask runs after the function that created it exits, and only if the stack is empty.

![Infographic showing one turn of the JavaScript event loop: run the oldest task to completion, run every microtask including ones queued by microtasks, then the browser may update rendering](/images/infographics/ig-javascript-event-loop-1.webp)

## Experiment 4: a 50 ms timer behind 300 ms of real work

The first three snippets used trivial functions, so nothing was slow. This one schedules a tracking call for 50 milliseconds from now and then runs a synchronous loop, the kind of work a heavy analytics script does when it parses a large payload.

```js
// blocking_demo.js
setTimeout(() => {
  trackingPixel();
}, 50);

// a real, blocking synchronous loop, not a simulated delay
const deadline = Date.now() + 300;
while (Date.now() < deadline) {
  // heavy synchronous analytics parsing happens here
}
```

Guess when `trackingPixel()` runs.

![Terminal output from blocking_demo.js: a setTimeout callback requested at 50 milliseconds fired at t=379ms, 329 milliseconds late, after a blocking synchronous loop finished](/images/infographics/ig-javascript-event-loop-output-2.webp)

*Real output from blocking_demo.js, captured when we first published this guide.*

The timer was due at 50 ms. It fired at 379 ms, 329 ms late. The loop couldn't even check its timer queue until the synchronous work finished, because that work was the task on the stack.

So a requested delay on `setTimeout` is a minimum, never a guarantee. Any synchronous work ahead of it, including a marketing tag parsing a large JSON payload, pushes the real fire time later, sometimes by hundreds of milliseconds.

## Tasks vs microtasks in the JavaScript event loop

The four experiments reduce to one table, based on the MDN microtask guide and execution model page linked above.

| | Tasks | Microtasks |
|---|---|---|
| Created by | Running a script, user events such as clicks, `setTimeout` and `setInterval` callbacks | Promise callbacks, `MutationObserver`, `queueMicrotask()` |
| When they run | One per turn of the loop, oldest first | After the function that created them exits and the stack is empty, all of them, before the next task |
| New ones queued while the queue runs | Wait for a later turn | Run in the same drain, before any task |
| Rendering | The browser may update rendering after a task and its microtasks | Rendering waits until the microtask queue is empty |
| Main risk | One long task blocks input and rendering | Microtasks that keep queuing microtasks can stall the page |
| Seen in | Experiments 1, 3 and 4 (timer callbacks) | Experiments 1, 2 and 3 (promise and `queueMicrotask` callbacks) |

## How a blocked loop hurts INP

Experiment 4 is more than a curiosity. The same long task that delayed a timer also delays a real person's click.

web.dev's [INP article](https://web.dev/articles/inp) defines Interaction to Next Paint as the latency of every click, tap and keyboard interaction on a page. Hover, scroll and zoom don't count. The reported value is the longest interaction, ignoring outliers (one highest interaction is dropped for every 50). INP replaced First Input Delay, which only measured the input delay of the first interaction, and it is now a stable Core Web Vital.

The thresholds are measured at the 75th percentile of page loads, separately for mobile and desktop:

| INP value | Rating | What it usually means for the loop |
|---|---|---|
| 200 ms or less | Good | Tasks are short enough that input gets a turn quickly |
| Over 200 ms, up to 500 ms | Needs improvement | Some interactions wait behind long tasks or heavy handlers |
| Over 500 ms | Poor | Long tasks, heavy handlers or slow rendering on many page loads |

web.dev splits each interaction into three phases, and each one maps to part of the loop. Input delay is the time a click spends waiting behind whatever task is already running. Processing duration is your event handlers, all sharing one call stack. Presentation delay is the browser rendering the next frame after the handlers finish.

![Infographic mapping the three INP phases to the event loop: input delay waits behind a long task, processing duration is event handlers, presentation delay is rendering, with a target of 200 ms or less](/images/infographics/ig-javascript-event-loop-2.webp)

During load, the same long tasks show up as [Total Blocking Time](/what-is-total-blocking-time-tbt/) in a Lighthouse audit. Our [guide to Interaction to Next Paint](/interaction-to-next-paint-inp-explained/) covers the metric in more depth, and the [Core Web Vitals guide](/core-web-vitals-2026/) connects it to the score you see in Search Console.

To see long tasks yourself, record a page load in Chrome DevTools' Performance panel with your marketing tags installed. Any solid bar on the main thread longer than about 50 milliseconds is a long task, and it blocks everything else the way Experiment 4 did.

### A real case: redBus

web.dev's [redBus case study](https://web.dev/case-studies/redbus-inp?hl=en) shows the numbers moving. On its search page, the team debounced a scroll handler, added `requestAnimationFrame`, and fetched 10 results instead of 30. INP on that page went from 870 to 900 ms down to 350 to 370 ms. Syncing Redux only on blur improved INP by 72%. Overall, redBus reported a 7% increase in sales.

## Third party tags run on the same loop

You don't have to write an app to be affected by any of this. Every tag added through [Google Tag Manager](/google-tag-manager-explained-for-beginners/), every GA4 snippet and every pixel runs on the same call stack as the rest of the page. A container with a dozen tags, each doing its own synchronous parsing on load, adds up fast.

web.dev's [Optimize INP guide](https://web.dev/articles/optimize-inp) says to reduce long tasks on the main thread, including script evaluation during load. A tag that parses a large payload before it fires is exactly that kind of task.

How a script is loaded changes when its work lands:

| Script loading method | Blocks page rendering? | Typical use |
|---|---|---|
| Plain synchronous script tag | Yes, until it finishes downloading and running | Avoid for anything but critical inline setup |
| `async` script tag | No, but runs the moment it is ready, in any order | Independent tags, most tracking pixels |
| `defer` script tag | No, runs after parsing, in source order | Scripts that depend on the full DOM existing |
| Google Tag Manager container | No, loads async by default | Most marketing and analytics tags |

Async loading keeps the download out of the way, but it doesn't change the event loop. Once an async script runs, its work is still a task on the same stack, and a click that arrives during it still waits.

## Breaking up long tasks on purpose

Once the loop makes sense, the fixes are versions of one idea: keep each task short enough that input gets a turn in between.

### Chunk a long loop with setTimeout

A `setTimeout` callback runs in a new task, which is why web.dev lists it as one way to break up work. Splitting a big loop into chunks, each scheduled with `setTimeout(fn, 0)`, sends the work back through the task queue between chunks, so the browser can respond to input and paint along the way.

```js
function processInChunks(items, handleItem, chunkSize = 50) {
  let i = 0;
  function runChunk() {
    const end = Math.min(i + chunkSize, items.length);
    for (; i < end; i++) handleItem(items[i]);
    if (i < items.length) setTimeout(runChunk, 0); // yield, then continue in a new task
  }
  runChunk();
}
```

A promise chain would not work here. As Experiment 2 showed, microtasks all run before the loop gets back to input, so chaining chunks through `.then()` keeps the page blocked just as long.

The earlier version of this guide also pointed to the newer `scheduler.yield()` API, which web.dev's INP guidance mentions next to `setTimeout` as a way to yield back to the browser between chunks.

### Update the UI first, defer the rest

The Optimize INP guide suggests a pattern for input handlers: make the visible update right away, then push non critical work past the next frame.

```js
button.addEventListener('click', () => {
  showSavedState(button); // the update the user is waiting to see

  requestAnimationFrame(() => {
    setTimeout(() => {
      sendAnalyticsEvent('save_click'); // non critical work, in a later task
      syncToServer();
    }, 0);
  });
});
```

The same guide says yielding indiscriminately is better than not yielding at all, and that the best moment to yield is right after the UI update.

### Watch rendering too

Presentation delay is the third phase, and the guide names causes that have nothing to do with timers. Layout thrashing, where JavaScript changes styles and then reads them back in the same task, forces extra work. A large DOM raises the cost of rendering. `content-visibility` lets the browser render off screen elements lazily. And large client side HTML rendering blocks yielding, while HTML streamed from the server is parsed in pieces.

### Debounce, or move work off the main thread

Scroll and resize handlers tied to marketing features, such as a sticky promo banner or a scroll triggered popup, are a direct fit for the [debounce and throttle patterns](/javascript-debounce-vs-throttle/) we covered earlier. For heavy computation that doesn't need the DOM, our guide to [JavaScript Web Workers](/javascript-web-workers/) shows how to move it off the main thread.

## Where to start on a slow marketing page

Start with measurement, not assumptions. Record a load and a few interactions in the Performance panel, find the bars longer than 50 ms on the main thread, and trace each one back to a script. Then go tag by tag.

Remove tags nobody uses. Load the rest async, and tighten trigger conditions in Tag Manager so each tag fires only where it is needed. A marketing team can do much of that without writing code. A heavy custom script that parses a large payload on load usually still needs a developer to split it into chunks or defer it.

For your own handlers, remember Experiment 4: anything synchronous in a click handler delays the paint the visitor is waiting for. Do the visible update first, and push tracking calls and server syncs into a later task. Keep microtasks for small follow up work, never for long loops.

The event loop will always run one task at a time. The job is to make sure no single task is long enough for a visitor to notice.
