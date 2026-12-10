# YASH MATHUR — FRONTEND INTERVIEW BIBLE
### React + JavaScript + Web Basics — Magma / FAANG / SDE Bar

**Goal:** One file so you can explain **HTML/CSS/JS fundamentals → React → TypeScript → Next.js → performance → system thinking** without hesitation.

**Companion files:**
- `INTERVIEW_MASTER_GUIDE.md` — resume/projects
- `INTERVIEW_ML_AI_BIBLE.md` — ML/AI
- `INTERVIEW_DEVOPS_BIBLE.md` — DevOps/cloud
- `INTERVIEW_FINSIGHT.md` — FinSight UI + API flow

**Your frontend anchors (use in answers):**
| Concept | Your proof |
|---------|------------|
| React + TypeScript + Vite | FinSight SPA (Home/Upload/Chat + citations) |
| React Router + Context | DocumentContext, ApiStatusContext |
| Next.js App Router / API routes | Pramana, Tata dashboard, Oceara |
| Forms / FormData upload | FinSight PDF upload |
| Fetch + loading/error UX | Chat typing indicator, API status banner |
| Framer Motion / polished UI | FinSight landing animations |
| Tailwind / CSS | Tata dashboard, product UIs |
| SWR / data fetching | Tata predictions polling |

---

# TABLE OF CONTENTS

**PART A** — Interview Game Plan  
**PART B** — How the Web Works (Browser fundamentals)  
**PART C** — HTML Essentials  
**PART D** — CSS Essentials  
**PART E** — JavaScript Deep Fundamentals  
**PART F** — TypeScript for Interviews  
**PART G** — React Core (must master)  
**PART H** — Hooks, State, Effects, Patterns  
**PART I** — Next.js + Routing + Data Fetching  
**PART J** — Performance, Accessibility, Testing  
**PART K** — Frontend System Design & Your Apps  
**PART L** — 140+ Q&A + Cheat Sheets + 14-Day Plan  

---

# PART A — INTERVIEW GAME PLAN

## A1. What frontend interviews test

| Round | Focus | Win condition |
|-------|-------|---------------|
| JS fundamentals | Closures, this, event loop, promises | Clear mental model + tiny example |
| React | Rendering, hooks, state, keys, effects | Explain *why*, not only API |
| Coding | Build UI / hooks / flatten data | Clean components + edge cases |
| CSS/layout | Flex/Grid, responsive | Can reason visually |
| Machine coding | Mini app in 45–90 min | Ship working + readable |
| Conceptual | Virtual DOM, reconciliation, perf | Trade-offs |

## A2. Answer template

> **Definition → Browser/React behavior → Tiny example → Pitfall → How I used it in FinSight/Pramana/Tata**

## A3. Honest positioning

> “I ship production React/Next UIs end-to-end — uploads, chat, dashboards, typed API clients — and I know JS fundamentals under the framework.”

---

# PART B — HOW THE WEB WORKS

## B1. High-level request path
```
URL → DNS → TCP/TLS → HTTP request → Server response (HTML/JSON)
Browser parses HTML → builds DOM
Fetches CSS/JS → CSSOM + run JS
Render tree → Layout → Paint → Composite
```

## B2. DOM, CSSOM, Render tree
- **DOM:** document object model (tree of HTML nodes)
- **CSSOM:** style rules tree
- Browser combines them → render tree → layout (geometry) → paint (pixels)

## B3. Critical rendering path
Minimize blocking CSS/JS for faster first paint. Defer non-critical JS (`defer`/`async`).

## B4. Client-side vs Server-side rendering
| CSR (Vite React SPA) | SSR/SSG (Next.js) |
|----------------------|-------------------|
| Browser downloads JS shell, then renders | Server sends HTML first |
| Great for apps behind auth/dashboards | Better SEO/first paint for marketing |
| FinSight style | Pramana/Oceara marketing + apps |

## B5. SPA idea
Single HTML page; JS router swaps views without full reload. React Router / Next App Router.

## B6. REST from the frontend
`fetch`/`axios` → HTTP verbs → JSON. Handle loading, error, empty, success states (your chat UX).

## B7. CORS (frontend view)
Browser blocks reading cross-origin responses unless server allows.  
**FinSight:** same-origin `/api` proxy via Vercel rewrites avoids many CORS headaches.

## B8. Cookies vs localStorage vs sessionStorage vs memory
| Storage | Sent with requests? | Lifetime | Use |
|---------|---------------------|----------|-----|
| Memory (React state) | No | Tab session until refresh | UI state |
| sessionStorage | No | Tab | Temporary |
| localStorage | No | Until cleared | Preferences (not secrets) |
| Cookies | Yes (if not careful) | Configurable | Auth sometimes (httpOnly secure) |

**Never store API keys in frontend.** OpenAI/Pinecone keys stay on backend (FinSight rule).

---

# PART C — HTML ESSENTIALS

## C1. Semantic tags (interview love)
`header`, `nav`, `main`, `section`, `article`, `aside`, `footer`, `button`, `label`, `form`  
Why: accessibility, SEO, readability.

## C2. Forms
```html
<form>
  <label for="q">Question</label>
  <input id="q" name="q" />
  <button type="submit">Send</button>
</form>
```
- `label` tied to input
- `button` inside form defaults to submit — set `type="button"` when not submitting

## C3. File input / drag-drop (FinSight upload)
`<input type="file" accept="application/pdf" />` + drag events; build `FormData` for multipart upload.

## C4. Accessibility basics (a11y)
- Semantic HTML first
- `alt` on images
- Keyboard focus visible
- `aria-*` when semantics aren’t enough
- Contrast

## C5. Meta viewport
```html
<meta name="viewport" content="width=device-width, initial-scale=1" />
```
Required for responsive mobile.

---

# PART D — CSS ESSENTIALS

## D1. Cascade, specificity, inheritance
Specificity roughly: inline > IDs > classes/attributes > elements.  
`!important` = last resort smell.

## D2. Box model
`content + padding + border + margin`  
`box-sizing: border-box` — make width include padding/border (standard reset).

## D3. Display
`block`, `inline`, `inline-block`, `none`, `flex`, `grid`

## D4. Flexbox (must master)
```css
.container {
  display: flex;
  justify-content: space-between; /* main axis */
  align-items: center;            /* cross axis */
  gap: 1rem;
  flex-wrap: wrap;
}
```
**Interview:** main axis vs cross axis; `flex: 1`; centering with flex.

## D5. Grid
```css
.grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}
```
2D layouts (dashboards — Tata KPI cards).

## D6. Positioning
`static | relative | absolute | fixed | sticky`  
Absolute positions relative to nearest positioned ancestor.

## D7. Responsive design
- Fluid units: `%`, `rem`, `vw`
- Media queries: `@media (max-width: 768px)`
- Mobile-first approach preferred

## D8. Rem vs em vs px
- `px` absolute
- `em` relative to parent font
- `rem` relative to root — predictable scaling

## D9. Stacking / z-index
Only works on positioned/flex/grid items; stacking contexts matter (modals).

## D10. Tailwind mental model (if asked)
Utility classes map to CSS (`flex`, `gap-4`, `md:grid-cols-3`). Faster UI iteration on dashboards.

## D11. Centering tricks
Flex/Grid centering; or margin auto for block widths.

---

# PART E — JAVASCRIPT DEEP FUNDAMENTALS

## E1. Types
Primitive: `string number boolean null undefined symbol bigint`  
Objects: objects, arrays, functions, dates…

`typeof null === "object"` — historic bug; know it.

## E2. var / let / const
| | Scope | Hoisting | Redeclare | Reassign |
|--|-------|----------|-----------|----------|
| var | function | undefined init | yes | yes |
| let | block | TDZ | no | yes |
| const | block | TDZ | no | no (binding) |

**Use const by default; let when reassign; avoid var.**

## E3. Hoisting & TDZ
Declarations hoisted; `let`/`const` in Temporal Dead Zone until init.

## E4. Equality
`==` coerces; `===` strict — **always prefer ===**.

## E5. Closures (CRITICAL)
Function remembers variables from outer lexical scope even after outer finished.

```js
function makeCounter() {
  let n = 0;
  return () => ++n;
}
const c = makeCounter();
c(); // 1
c(); // 2
```

**Use cases:** data privacy, hooks internals, partial application, event handlers.

## E6. `this` keyword (CRITICAL)
Depends on **how** function is called:
- Method: `obj.fn()` → `this` is obj
- Alone / loose: `undefined` (strict) / global
- `call/apply/bind` set `this`
- Arrow functions: **lexical this** (no own `this`)

## E7. Arrow vs function
Arrows: lexical `this`, no `arguments`, can’t be constructors.  
Great for callbacks; careful in object methods needing dynamic `this`.

## E8. Prototypes & inheritance (light)
Objects inherit via `[[Prototype]]` chain. Classes are syntactic sugar over prototypes.

```js
class Animal {
  speak() {}
}
class Dog extends Animal {}
```

## E9. Arrays — must-know methods
`map filter reduce find some every includes slice splice sort`  
**Immutability preference in React:** use map/filter/spread, don’t mutate.

```js
// update item immutably
items.map(i => i.id === id ? { ...i, done: true } : i)
```

## E10. Objects
Spread `{...a, b: 2}`, destructuring, `Object.keys/values/entries`, optional chaining `?.`, nullish `??`.

## E11. Event loop (CRITICAL)

```
Call stack
  ↑
Web APIs (timers, fetch, DOM events)
  ↑
Task queue (macrotasks: setTimeout, events)
Microtask queue (Promises .then, queueMicrotask) — drained FIRST after stack clears
```

**Order classic:**
```js
console.log('a');
setTimeout(() => console.log('b'), 0);
Promise.resolve().then(() => console.log('c'));
console.log('d');
// a d c b
```

## E12. Promises
States: pending → fulfilled | rejected  
`then/catch/finally`  
`Promise.all` fail-fast; `allSettled` wait all; `race` first settled; `any` first success.

## E13. async/await
Syntactic sugar over promises.

```js
async function load() {
  try {
    const res = await fetch('/api/health');
    if (!res.ok) throw new Error('bad status');
    return await res.json();
  } catch (e) {
    // handle
  }
}
```

## E14. fetch gotchas
- `fetch` only rejects on network failure — check `res.ok`
- JSON via `res.json()`
- AbortController to cancel

## E15. Modules
`import/export` ESModules (Vite/Next). `default` vs named exports.

## E16. Debounce vs throttle
- **Debounce:** wait until quiet (search input)
- **Throttle:** at most once per interval (scroll)

## E17. Event bubbling / capturing / delegation
Events bubble up. Delegation: listen on parent, filter `event.target` — efficient for lists.

`event.preventDefault()`, `event.stopPropagation()`.

## E18. Deep vs shallow copy
Spread/Object.assign = shallow. Nested needs structuredClone/JSON tricks (JSON drops functions/dates quirks).

## E19. Truthy / falsy
Falsy: `false 0 -0 0n '' null undefined NaN`

## E20. Common interview snippets to practice
- Flatten array
- Dedupe
- Deep clone light
- Debounce implementation
- Promise retry
- GroupBy
- Infinite flatten reduce

---

# PART F — TYPESCRIPT FOR INTERVIEWS

## F1. Why TypeScript
Static types catch bugs before runtime; better IDE autocomplete; clearer API contracts (FinSight `Citation`, upload response).

## F2. Basic types
`string number boolean null undefined any unknown never void`  
Prefer `unknown` over `any` for safe narrowing.

## F3. Interfaces vs types
Both describe shapes. Interfaces extendable via `extends` / declaration merging.  
Types can do unions/intersections more naturally.

```ts
interface Citation {
  source: string;
  page: number;
  excerpt: string;
  score?: number;
}

type ApiResult = { ok: true; data: Citation[] } | { ok: false; error: string };
```

## F4. Union, intersection, literals
`type Status = 'online' | 'offline' | 'waking'`  
`type AandB = A & B`

## F5. Generics
```ts
function identity<T>(x: T): T { return x; }
type ApiResponse<T> = { data: T; error?: string };
```

## F6. Narrowing
`typeof`, `in`, discriminated unions, equality checks.

## F7. Optional & readonly
`score?: number`, `readonly id: string`

## F8. Typing React
```ts
type Props = { title: string; onClose: () => void };
function Modal({ title, onClose }: Props) { /* ... */ }
```
`useState<Citation[]>([])`, `React.ChangeEvent<HTMLInputElement>`

## F9. Your FinSight line
> “API responses have fixed shapes — TypeScript prevents citation/upload mismatches at compile time.”

---

# PART G — REACT CORE (MUST MASTER)

## G1. What is React?
Library for building UIs from **components**. UI = function of state. When state changes, React re-renders and updates the DOM efficiently via reconciliation.

## G2. Why React (talk track)
- Component reuse
- Declarative UI
- Huge ecosystem
- Strong mental model for complex UIs (chat, dashboards)

## G3. JSX
Syntax sugar for `React.createElement`.  
Must return **one root** (or fragment `<>...</>`).  
`className` not `class`; `htmlFor` not `for`.

## G4. Components
**Function components** (modern standard):

```tsx
function Button({ label, onClick }: { label: string; onClick: () => void }) {
  return <button onClick={onClick}>{label}</button>;
}
```

## G5. Props
Inputs from parent → child. **Read-only.**  
Lift state up when siblings need shared data.

## G6. State
Component memory. Changing state schedules re-render.

```tsx
const [question, setQuestion] = useState('');
```

## G7. One-way data flow
Data flows down via props; events flow up via callbacks.

```
Parent state → props → Child UI
Child event → callback → Parent setState
```

## G8. Rendering mental model
1. Initial render → Virtual DOM tree  
2. setState → re-render function  
3. Diff (reconcile) old vs new  
4. Commit changes to real DOM  

## G9. Virtual DOM — accurate explanation
Not “faster than DOM always.” It’s a **strategy** enabling declarative UI: React computes minimal updates. Real performance still needs memoization, list keys, avoiding wasted renders, virtualization for huge lists.

## G10. Reconciliation & keys (CRITICAL)
For lists, `key` identity tells React which item moved/updated/removed.

```tsx
messages.map(m => <ChatMessage key={m.id} message={m} />)
```

**Never use index as key** if list can reorder/insert (causes bugs/state mixups). Prefer stable ids.

## G11. Controlled vs uncontrolled inputs
**Controlled:** value + onChange from React state (forms, chat box) — source of truth in React.  
**Uncontrolled:** ref reads DOM value — useful for file inputs sometimes.

FinSight chat = controlled input.

## G12. Forms & FormData
```tsx
const fd = new FormData();
fd.append('file', file);
await fetch('/api/upload', { method: 'POST', body: fd });
// don't set Content-Type manually for FormData — browser sets boundary
```

## G13. Conditional rendering
`&&`, ternary, early return. Avoid `0 && <Comp>` trap (renders 0).

## G14. Composition over inheritance
`children` prop, wrapper layout components (`Layout` in FinSight).

## G15. Lifting state up
Shared state lives in closest common ancestor. Context when prop drilling hurts.

## G16. Prop drilling problem
Passing props through many layers → Context or composition.

## G17. React is a runtime library
Need a build tool: **Vite** (FinSight) or **Next.js** bundler.

---

# PART H — HOOKS, STATE, EFFECTS, PATTERNS

## H1. Rules of Hooks
1. Only call at **top level** (no loops/conditions)
2. Only call from React functions  
Why: Hooks rely on call order.

## H2. useState
```tsx
const [value, setValue] = useState(initial);
setValue(v);
setValue(prev => prev + 1); // functional update — safe for stale closures
```

Batching: multiple setStates in event handler batch (React 18 automatic batching wider).

## H3. useEffect (CRITICAL — most common footguns)

```tsx
useEffect(() => {
  // side effects: fetch, subscriptions, timers
  return () => {
    // cleanup
  };
}, [deps]);
```

| Deps | Behavior |
|------|----------|
| `[]` | Mount once (+ cleanup on unmount) |
| `[a,b]` | When a/b change |
| omitted | Every render — usually wrong |

**Effects are for synchronizing with external systems**, not for deriving state (derive in render instead).

### Fetch pattern
```tsx
useEffect(() => {
  let cancelled = false;
  (async () => {
    const data = await api.getHealth();
    if (!cancelled) setHealth(data);
  })();
  return () => { cancelled = true; };
}, []);
```

### Infinite loop classic
`useEffect(() => setX(x+1))` without deps / wrong deps → loop.

## H4. useRef
- Persist mutable value across renders **without** re-render
- Hold DOM node: `const inputRef = useRef<HTMLInputElement>(null)`

## H5. useContext
Share data without drilling — FinSight `DocumentContext`, `ApiStatusContext`.

```tsx
const Docs = createContext(null);
// Provider value={{ docs, setDocs }}
// Consumer: useContext(Docs)
```

**When Context is wrong:** high-frequency values causing wide re-renders → split context or use store.

## H6. useMemo / useCallback
- `useMemo(() => compute(a), [a])` cache computed value
- `useCallback(fn, [deps])` cache function identity  

**Don’t sprinkle everywhere.** Use when expensive calc or child memo depends on referential equality. With React Compiler (newer), often less needed — know the interview answer: measure first.

## H7. React.memo
Skip re-render if props shallow equal. Works with careful useCallback/memo.

## H8. useReducer
For complex state transitions (multi-field forms, state machines).

```tsx
const [state, dispatch] = useReducer(reducer, initial);
```

## H9. Custom hooks
Extract reusable logic: `useDocumentUpload()`, `useApiHealth()`.  
Must start with `use`.

## H10. Derived state anti-pattern
Don’t mirror props into state unless you intentionally need a draft. Prefer computing during render.

## H11. Stale closure
Handler/effect sees old state because it captured previous render. Fix: functional updates, correct deps, refs for latest value.

## H12. Keys + state reset
`key={documentId}` on chat remounts state when document switches — powerful pattern.

## H13. Error boundaries
Class components (or libraries) catch render errors in children. Not catch event/async errors.

## H14. Portals
Render modals outside parent DOM hierarchy (`createPortal`) for z-index/overflow.

## H15. Concurrent features (React 18 talking points)
- Automatic batching
- `useTransition` — mark non-urgent updates
- `useDeferredValue` — defer expensive UI  
Good signal if you mention calmly without faking production expertise.

## H16. State management choices

| Tool | When |
|------|------|
| Local useState | Local UI |
| Context | Sparse shared app state (FinSight docs) |
| Redux/Zustand | Large shared client state |
| Server state (SWR/React Query) | API cache, revalidate (Tata SWR) |
| URL state | Filters/shareable views |

**FinSight:** Context enough — say why you didn’t need Redux.

## H17. Client data fetching libraries
**SWR / React Query:** cache, revalidateOnFocus, polling, dedupe.  
Tata dashboard: SWR for predictions/alerts refresh.

## H18. Auth on frontend (concepts)
JWT in memory/httpOnly cookie; attach Authorization header; protect routes; never trust UI alone — backend must authorize.

---

# PART I — NEXT.JS + ROUTING + DATA FETCHING

## I1. What Next.js adds over CRA/Vite React
- File-based routing
- SSR/SSG/ISR options
- API routes / Route Handlers
- Image/font optimizations
- Excellent Vercel deploy

## I2. App Router concepts (modern)
```
app/
  page.tsx          → /
  layout.tsx        → shared chrome
  upload/page.tsx   → /upload
  api/health/route.ts → API endpoint
```

**Server Components vs Client Components:**
- Default Server Components (no hooks, can hit DB)
- `'use client'` for interactivity (state, effects)

**Interview honesty:** FinSight uses Vite SPA + separate FastAPI; Pramana/Tata/Oceara use Next-style full-stack.

## I3. React Router (FinSight)
```tsx
<Routes>
  <Route path="/" element={<HomePage />} />
  <Route path="/upload" element={<UploadPage />} />
  <Route path="/chat" element={<ChatPage />} />
</Routes>
```

## I4. Navigation
`<Link>` for client nav; `useNavigate()` / `router.push` programmatic.

## I5. Data fetching patterns
| Pattern | Where |
|---------|-------|
| `useEffect` + fetch | Simple CSR |
| SWR/React Query | Cached CSR |
| Next server fetch | SSR |
| Route handlers | BFF endpoints |

## I6. Env vars on frontend
`VITE_*` or `NEXT_PUBLIC_*` embedded in client bundle — **public**. Secrets only on server.

## I7. Images
Next `<Image>` does optimization/sizing. In Vite use careful sizing + lazy load.

## I8. Why FinSight chose Vite not Next
> “SPA talking to separate FastAPI — Vite is simpler; Next SSR wasn’t required for the product.”

Shows decision-making.

---

# PART J — PERFORMANCE, ACCESSIBILITY, TESTING

## J1. Frontend performance checklist
- Code split / lazy routes (`React.lazy` + `Suspense`)
- Compress images
- Avoid unnecessary re-renders
- Virtualize long lists
- Debounce search
- Cache API responses
- CDN (Vercel)
- Minimize bundle size (check imports)

## J2. Web Vitals (name them)
| Metric | Meaning |
|--------|---------|
| LCP | Largest contentful paint |
| INP/FID | Interactivity |
| CLS | Layout shift |

## J3. Re-render reduction
- State colocated low in tree
- Memoization selective
- Stable keys
- Don’t put huge objects inline if child memoized

## J4. Accessibility quick hits
- Buttons are `<button>` not clickable divs
- Forms have labels
- Focus traps in modals
- Keyboard paths for upload/chat

## J5. Testing pyramid (frontend)
| Type | Tools | What |
|------|-------|------|
| Unit | Jest/Vitest | pure functions/hooks |
| Component | Testing Library | user-centric UI |
| E2E | Playwright/Cypress | full flows |

**RTL philosophy:** test what users see/do, not implementation details.

## J6. Security on frontend
- XSS: React escapes text by default; dangerous `dangerouslySetInnerHTML`
- Don’t trust query params
- CSRF considerations with cookies
- No secrets in bundle

---

# PART K — FRONTEND SYSTEM DESIGN & YOUR APPS

## K1. How to answer “Design the frontend for X”

1. Users & key screens  
2. Information architecture / routes  
3. State: local vs global vs server  
4. Data fetching & caching  
5. Auth  
6. Optimistic UI / empty / error / loading  
7. Perf & accessibility  
8. Observability (errors, analytics)  
9. Build/deploy  

## K2. FinSight UI architecture (DRAW THIS)

```
App
 ├ Layout (nav)
 ├ HomePage (marketing)
 ├ UploadPage
 │   └ drag-drop → FormData POST /upload → DocumentContext
 └ ChatPage
     ├ question input (controlled)
     ├ messages list (keys=id)
     ├ Citations cards
     └ ApiStatusBanner ← ApiStatusContext (/health)
```

**Flows:**
- Upload success stores `document_id` → chat scoped retrieval  
- Chat POST `/chat` → answer + citations render  
- Banner handles offline/waking/degraded  

## K3. Tata dashboard architecture
```
Next pages → SWR hooks → /api/predictions|alerts|ml-metrics
 → KPI cards, charts (Recharts), tables, equipment detail
```

## K4. Pramana chat / lead UI
```
Chat UI → API → LLM extract → show confirmation / status
Role: clear feedback, don’t block on long AI calls without loading UX
```

## K5. Component design quality signals
- Small focused components  
- Typed props  
- One concern per component  
- Reusable UI primitives (`Button`, `Badge`)  
- Pages orchestrate; children present  

## K6. Styling strategies trade-offs
| Approach | Pros | Cons |
|----------|------|------|
| Plain CSS | Full control | Scaling naming |
| CSS Modules | Scoped | More files |
| Tailwind | Fast utility | Class noise |
| CSS-in-JS | Dynamic | Runtime cost / complexity |

## K7. Animation
Framer Motion for intentional presence (FinSight). Prefer subtle; don’t block usability.

## K8. Machine coding tips (45–90 min rounds)
1. Read requirements; list components  
2. Scaffold layout  
3. Wire state  
4. Fetch/mock  
5. Edge cases (empty/error)  
6. Polish last  
Narrate as you go.

---

# PART L — 140+ Q&A, CHEATS, 14-DAY PLAN

## L1. WEB / HTML / CSS

**Q1. What is the DOM?**  
A: Tree representation of HTML that JS can read/update.

**Q2. Critical rendering path?**  
A: HTML/CSS → render tree → layout → paint → composite.

**Q3. Semantic HTML why?**  
A: A11y, SEO, clearer structure.

**Q4. Box model?**  
A: content + padding + border + margin; border-box includes pad/border in width.

**Q5. Flex vs Grid?**  
A: Flex 1D; Grid 2D.

**Q6. rem vs em?**  
A: rem→root; em→parent font.

**Q7. How center a div?**  
A: Flex/grid place-items/justify center; or margin auto with width.

**Q8. Specificity?**  
A: inline > id > class > element; avoid !important.

**Q9. Sticky vs fixed?**  
A: sticky in flow until threshold; fixed viewport-relative.

**Q10. Mobile-first?**  
A: Base styles for mobile; add complexity via min-width queries.

---

## L2. JAVASCRIPT CORE

**Q11. var vs let vs const?**  
A: function vs block scope; const default.

**Q12. Closure?**  
A: Fn + remembered lexical environment.

**Q13. Explain event loop.**  
A: Stack → microtasks (promises) → macrotasks (timeouts/events).

**Q14. Promise vs async/await?**  
A: await sugar over promises; try/catch for errors.

**Q15. == vs ===?**  
A: Coercion vs strict; use ===.

**Q16. this in arrow function?**  
A: Lexical this from enclosing scope.

**Q17. map vs forEach?**  
A: map returns new array; forEach side effects.

**Q18. How debounce works?**  
A: Delay fn until no calls for X ms.

**Q19. Event delegation?**  
A: Parent listener handles child events via bubbling.

**Q20. null vs undefined?**  
A: undefined = missing; null = intentional empty.

**Q21. What is hoisting?**  
A: Declarations processed before execution; TDZ for let/const.

**Q22. Promise.all vs allSettled?**  
A: all fail-fast; allSettled waits every outcome.

**Q23. Shallow vs deep copy?**  
A: Spread shallow; nested shared refs.

**Q24. Pure function?**  
A: Same in→same out; no side effects.

**Q25. What is a microtask?**  
A: Promise jobs queued; run before next macrotask.

**Q26. Optional chaining?**  
A: `obj?.a?.b` short-circuits on nullish.

**Q27. Nullish coalescing?**  
A: `a ?? b` only if null/undefined (not 0/'').

**Q28. Destructure with rename?**  
A: `const { page: p } = citation`.

**Q29. Why immutability in UI apps?**  
A: Predictable updates; React change detection friendlier.

**Q30. Module vs script?**  
A: Modules scoped, deferred by default, import/export.

---

## L3. TYPESCRIPT

**Q31. Why TS?**  
A: Static checking + better DX/contracts.

**Q32. interface vs type?**  
A: Similar; types excel at unions; interfaces extend cleanly.

**Q33. any vs unknown?**  
A: any disables checks; unknown forces narrowing.

**Q34. Generics why?**  
A: Reusable typed patterns without losing type info.

**Q35. Discriminated union?**  
A: Shared literal tag field for safe narrowing.

**Q36. How type a React props object?**  
A: `type Props = {...}; function C(props: Props)`.

**Q37. Optional prop?**  
A: `score?: number`.

**Q38. Enum vs union literals?**  
A: Prefer string unions for many codebases; enums also fine.

---

## L4. REACT CORE

**Q39. What is React?**  
A: Component UI library; declarative; state-driven renders.

**Q40. Virtual DOM?**  
A: In-memory tree to compute efficient DOM updates — not magic always-faster.

**Q41. Props vs state?**  
A: Props in from parent; state owned internally.

**Q42. Why keys in lists?**  
A: Stable identity for reconciliation.

**Q43. Why not index keys?**  
A: Reorder/insert corrupts component state mapping.

**Q44. Controlled component?**  
A: Form value driven by React state.

**Q45. Uncontrolled?**  
A: DOM holds value; read via ref.

**Q46. One-way data flow?**  
A: Data down, events up.

**Q47. What triggers re-render?**  
A: State/props/context change (and parent render for children by default).

**Q48. Reconciliation?**  
A: Diffing previous and next trees to update DOM.

**Q49. Fragments why?**  
A: Group children without extra DOM node.

**Q50. Lifting state up?**  
A: Move state to common ancestor for sharing.

**Q51. Prop drilling?**  
A: Passing props through intermediate components — Context/composition helps.

**Q52. Composition?**  
A: children/slots over inheritance.

**Q53. SPA?**  
A: Client routing without full page reloads.

**Q54. JSX compiles to what?**  
A: Element creation calls / jsx runtime.

**Q55. Why React escapes text?**  
A: XSS mitigation by default.

---

## L5. HOOKS

**Q56. Rules of Hooks?**  
A: Top level only; React functions only; stable order.

**Q57. useEffect purpose?**  
A: Sync with external systems; cleanup.

**Q58. Empty deps []?**  
A: Run after mount once (strict mode may double-invoke in dev).

**Q59. Missing deps danger?**  
A: Stale closures / bugs; exhaustive-deps helps.

**Q60. Cleanup why?**  
A: Avoid memory leaks / race setState on unmounted.

**Q61. useRef vs useState?**  
A: Ref mutable no re-render; state re-renders.

**Q62. useMemo when?**  
A: Expensive compute or stable referential equality needs.

**Q63. useCallback when?**  
A: Stable fn identity for memoized children/effects.

**Q64. useContext when?**  
A: Avoid drilling for infrequent shared state.

**Q65. Custom hook?**  
A: Reusable stateful logic starting with use.

**Q66. Functional setState?**  
A: `setN(n => n+1)` uses latest prior state.

**Q67. Stale closure example?**  
A: Effect/handler capturing old state — fix deps/functional updates.

**Q68. useReducer vs useState?**  
A: Complex transitions → reducer.

**Q69. React.memo?**  
A: Skip render if props shallow equal.

**Q70. Can hooks be conditional?**  
A: No.

**Q71. Fetch in useEffect race?**  
A: Cancel flag / AbortController.

**Q72. Derive state in effect anti-pattern?**  
A: Prefer computing during render when possible.

**Q73. useTransition?**  
A: Mark non-urgent state updates to keep UI responsive.

**Q74. Strict Mode double effect?**  
A: Dev-only to surface missing cleanup.

**Q75. Context re-render issue?**  
A: All consumers re-render on value change — split providers/memoize value.

---

## L6. NEXT / TOOLING / FETCHING

**Q76. Vite vs CRA?**  
A: Vite uses native ESM + fast HMR; modern default.

**Q77. Why Next.js?**  
A: Routing, SSR/SSG, API routes, deploy story.

**Q78. CSR vs SSR?**  
A: Render in browser vs server HTML first.

**Q79. What is hydration?**  
A: Client React attaches to server HTML.

**Q80. NEXT_PUBLIC_ meaning?**  
A: Exposed to browser bundle — not secret.

**Q81. SWR benefit?**  
A: Cache + revalidate + simpler server-state.

**Q82. React Query vs Context?**  
A: Server cache vs client UI state — different jobs.

**Q83. Code splitting?**  
A: Load JS chunks on demand (lazy routes).

**Q84. Tree shaking?**  
A: Dead code elimination from bundle.

**Q85. Environment for FinSight frontend?**  
A: Vite proxy locally; Vercel rewrite to Render in prod.

**Q86. Why not put OpenAI key in React?**  
A: Bundle is public; anyone can steal.

**Q87. FormData Content-Type?**  
A: Let browser set multipart boundary.

**Q88. How handle upload progress?**  
A: XHR/fetch streams or libs; show % UI.

**Q89. App Router client component marker?**  
A: `'use client'`.

**Q90. Link vs <a>?**  
A: Link client-navigates without full reload in SPA/Next.

---

## L7. PERF / A11Y / SECURITY / TESTING

**Q91. LCP?**  
A: Largest contentful paint — loading performance.

**Q92. CLS?**  
A: Unexpected layout shift.

**Q93. Virtualize lists why?**  
A: Render only visible rows for huge lists.

**Q94. Debounce search why?**  
A: Cut API spam while typing.

**Q95. Accessible button?**  
A: Real `<button>`, keyboard, focus styles.

**Q96. alt attribute?**  
A: Image description for screen readers / failure.

**Q97. XSS in React?**  
A: Default escape helps; avoid dangerous HTML; sanitize.

**Q98. Testing Library principle?**  
A: Test user behavior not internals.

**Q99. Unit vs E2E?**  
A: Fast isolated vs full browser flows.

**Q100. Bundle analysis?**  
A: Inspect large deps; import only needed modules.

---

## L8. SCENARIO / PROJECT QUESTIONS

**Q101. Walk through FinSight upload UI.**  
A: Drag-drop → validate PDF → FormData POST → show page/chunk counts → store document_id in context → enable chat.

**Q102. Walk through chat UI.**  
A: Controlled input → POST question → loading indicator → render answer + citation cards with page/excerpt.

**Q103. How avoid CORS issues?**  
A: Same-origin proxy `/api` to backend; CORS allowlist as backup.

**Q104. How show API waking state?**  
A: Health polling → ApiStatusContext → banner (offline/waking/degraded).

**Q105. Why Context not Redux in FinSight?**  
A: Small shared state (docs + api status); Redux overhead unnecessary.

**Q106. Design a dashboard frontend.**  
A: Layout → KPI row → charts → table → detail route; SWR for APIs; loading skeletons; error toasts.

**Q107. Machine coding: todo app requirements?**  
A: Add/toggle/filter; keys; controlled input; local state; persist optional.

**Q108. Infinite scroll approach?**  
A: IntersectionObserver → fetch page → append immutably → loading guard.

**Q109. Optimistic UI?**  
A: Update UI before server confirms; rollback on failure.

**Q110. File upload errors UX?**  
A: Type/size messages; scanned-PDF empty text error; retry.

**Q111. How structure folders?**  
A: `components/`, `pages/`, `api/`, `context/`, `types/` — FinSight style.

**Q112. Shared Button component why?**  
A: Consistent UX + one place for variants/a11y.

**Q113. Animations tradeoff?**  
A: Presence vs distraction/perf; prefer purposeful motion.

**Q114. Chat message list perf?**  
A: Stable keys; memo message row; virtualize if huge.

**Q115. How type citations from API?**  
A: Shared `Citation` interface matching backend schema.

---

## L9. MORE RAPID (116–145)

**Q116. What is reconciliation algorithm hint?** Same component type → update; different type → replace.  
**Q117. Why pure render?** Same props/state → same UI; side effects in effects.  
**Q118. What is batching?** Multiple setStates → one render.  
**Q119. DefaultValue vs value?** Uncontrolled initial vs controlled.  
**Q120. Fragments short syntax?** `<>...</>`.  
**Q121. Children prop type?** `React.ReactNode` commonly.  
**Q122. Portal use case?** Modals/tooltips outside overflow parents.  
**Q123. Error boundary catches?** Render errors in subtree — not async/events.  
**Q124. Hydration mismatch cause?** Server HTML ≠ first client render.  
**Q125. Suppress hydration warn carefully?** Rare; fix root cause.  
**Q126. useId?** Stable unique IDs for a11y labels under SSR.  
**Q127. flushSync?** Force sync flush — rare escape hatch.  
**Q128. Key on component reset state?** Yes — remount.  
**Q129. Derived filtered list?** `items.filter` during render / memo if heavy.  
**Q130. Local first state tip?** Keep state close to where used.  
**Q131. Global UI state examples?** Theme, auth user, toasts.  
**Q132. Server state examples?** Predictions list, health, documents remote.  
**Q133. Stale-while-revalidate?** Show cache immediately; refresh background (SWR).  
**Q134. CSRF basic idea?** Cross-site request with cookies — tokens/same-site.  
**Q135. Content Security Policy?** Header restricting script sources.  
**Q136. ARIA?** Extra accessibility semantics when HTML insufficient.  
**Q137. Focus management?** Move focus on route/modal open for keyboard users.  
**Q138. Prefetch?** Load code/data before navigation (Next Link).  
**Q139. Suspense?** Declarative loading boundary for lazy/async.  
**Q140. React Server Components benefit?** Less client JS; server data access.  
**Q141. Island architecture idea?** Hydrate interactive parts only.  
**Q142. Monorepo FE tip?** Shared UI package; clear boundaries.  
**Q143. Design tokens?** CSS variables for colors/spacing consistency.  
**Q144. Skeleton loaders why?** Perceived performance + less CLS.  
**Q145. Your 20s React pitch?** “I build typed React/Next UIs with solid state/fetch UX — FinSight upload/chat/citations and dashboards with SWR.”

---

## L10. CHEAT SHEETS

### JS event loop one-liner
`stack clear → microtasks → one macrotask → repeat`

### React render one-liner
`state/props change → render function → diff → commit DOM`

### Hooks deps one-liner
`effects sync externals; list every reactive value used; cleanup races`

### Immutable update
```js
setItems(items => items.map(i => i.id===id ? {...i, ...patch} : i))
```

### Fetch template
```ts
const res = await fetch(url, { method, headers, body });
if (!res.ok) throw new Error(await res.text());
return res.json();
```

### Flex center
```css
display:flex; justify-content:center; align-items:center;
```

### List hygiene
`stable key | controlled inputs | loading | empty | error`

---

## L11. WHITEBOARDS

### React data flow
```
State → View → Event → setState → State ...
```

### FinSight pages
```
/ → marketing
/upload → PDF → document_id
/chat → Q&A + citations
```

### Context
```
Provider value → consumers subscribe → re-render on value change
```

---

## L12. 14-DAY FRONTEND STUDY PLAN

| Day | Focus | Exit check |
|-----|-------|------------|
| 1 | Browser + DOM + HTML semantics | Explain CRP |
| 2 | CSS box/flex/grid/responsive | Center + 3-col responsive |
| 3 | JS types/closures/this | Code counter closure |
| 4 | Event loop/promises/async | Predict a/b/c/d order |
| 5 | Arrays/immutability/debounce | Implement debounce + map update |
| 6 | TypeScript props/unions | Type Citation + ApiResult |
| 7 | React mental model/props/state/keys | Build list with stable keys |
| 8 | Forms controlled + FormData upload | Mini upload UI |
| 9 | useEffect footguns + fetch races | Fetch with abort/cancel |
| 10 | Context + custom hooks | Rebuild tiny DocumentContext |
| 11 | Next vs Vite + SWR | Explain FinSight vs Tata choices |
| 12 | Perf + a11y + security | Web vitals + XSS answer |
| 13 | 145 Q&A rapid fire | Redo misses |
| 14 | Mock machine coding | Chat UI or dashboard cards timed |

**Daily:** 10 JS/React Qs + redraw FinSight component tree + 1 coding snippet.

---

## L13. FINAL MINDSET

Frontend interviews reward **mental models**:
- How browser paints
- How JS concurrency actually works
- How React renders and reconciles
- How you structure state and UX for real apps

Always finish with a project proof:
- **FinSight** → Vite React TS, Context, upload/chat, citations, status banner  
- **Tata** → Next dashboard + SWR + charts  
- **Pramana** → production Next/React product UI  

*— End of Frontend Interview Bible —*  
*If you can teach this file, Magma-level React screens won’t scare you.*
