# Changelog

All notable changes to `scrapper-tool` are recorded here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning follows [SemVer](https://semver.org/).

## [Unreleased]

## [4.9.0] - 2026-12-26

### Changed

- **Camoufox:** camoufox 0.5.9 -> 0.5.11, browser build 158.0.1-beta.41 ->
  159.0-beta.48 (the build camoufox 0.5.11 pairs with). Upstream renamed the
  project to Camoucat: camoufox 0.5.11 is now a shim over the new `camoucat`
  and `camoucore` packages and prints a FutureWarning on import. The
  `camoufox` import, CLI and `~/.cache/camoufox` all still work; CI's
  `CAMOUFOX_BUILD` pin moves to 159.0-beta.48, and its sync/set/fetch/active
  step was run locally against the new build on 2026-12-26. Live render and
  live probe tests: 5 passed.
- **Dependencies:** browserforge 1.2.4 -> 2.1.0 (our only call sites,
  `FingerprintGenerator` and `HeaderGenerator`, import and pass the suite),
  fastapi 0.168.0 -> 0.168.5, uvicorn 0.56.0 -> 0.58.0, prometheus-client
  0.26.0 -> 0.27.0, pyyaml 6.0.4 -> 6.0.5, openai 3.68.0 -> 3.76.1,
  sse-starlette 3.7.1 -> 4.0.2 and starlette 1.10.0 -> 1.11.2 (via mcp /
  fastapi), tokenizers 0.23.3 -> 1.0.1 (via crawl4ai); the rest of the lock
  refresh is transitive patch releases.
- **Tooling:** ruff 0.17.8 (pre-commit rev v0.17.8), mypy 2.5.0. mypy 2.5
  narrows the `llm` Literal exhaustively and flags the unknown-backend
  fallback in `get_llm_backend` as unreachable; the runtime guard stays, with
  a targeted ignore.
- **Impersonation ladder:** unchanged (`chrome154 -> chrome150 -> safari270 ->
  firefox160 -> chrome133a`). curl_cffi 0.17.1 is still the latest release, so
  there are no new profiles. Live canary 2026-12-26, chrome154:
  - tls.peet.ws/api/all: 200.
  - yad2.co.il/realestate/forsale: 200.

### Held back

- **Scrapling 0.5.4** and **crawl4ai 0.9.7** need `playwright>=1.63`;
  every camoufox/camoucat release, 0.5.11 included, needs `playwright<1.63`.
  They stay on 0.5.1 and 0.9.5 until camoufox lifts its cap.
- **httpx 0.29.0, pydantic 2.14.4, pydantic-settings 2.16.4:** browser-use
  0.13.14 pins httpx 0.28.1, pydantic 2.13.5 and pydantic-settings 2.15.0
  exactly.
- **browser-use 1.0.12 (cap `<0.14`):** its model writes Python cells run in a
  REPL subprocess that browser-use itself calls "not a sandbox", so hostile
  scraped pages could steer code execution; there is no action-only mode, so
  no sandbox. `Agent.run()` rejects `on_step_end`, and `ChatOllama` is
  removed.
- **mcp (cap `<3`)** and **camoufox (cap `<0.6`):** no release exists outside
  either cap.

## [4.8.0] - 2026-12-12

### Changed

- **Impersonation ladder:** `chrome154 -> chrome150 -> safari270 -> firefox160
  -> chrome133a` (was chrome152 / firefox155 in those rungs), from curl_cffi
  0.17.1, which added chrome154 and firefox160. The single-profile default in
  `http.py` moves to chrome154 too. Live probe on 2026-12-12, every profile in
  the new ladder:
  - tls.peet.ws/api/all: 200 for chrome154 (UA Chrome/154.0.0.0), chrome150,
    safari270, firefox160 (UA Firefox/160.0) and chrome133a.
  - yad2.co.il/realestate/forsale: 200 for the same five profiles.
  - chrome154 has the same JA4 (`t13d1517h2_8daaf6152771_cb7bf5808d99`),
    Akamai HTTP/2 hash and peetprint as chrome152, so it replaces chrome152
    instead of adding a rung. firefox160 has the same JA4 as firefox155.
- **Dependencies:** curl-cffi 0.17.0 -> 0.17.1, fastapi 0.165.0 -> 0.168.0,
  uvicorn 0.55.0 -> 0.56.0, uvloop 0.23.0 -> 0.24.0, cryptography 51.0.0 ->
  51.0.1, openai 3.62.2 -> 3.68.0, huggingface-hub 2.5.0 -> 2.7.0, pypdf 7.2.0
  -> 7.3.1, httpx2/httpcore2 2.17.0 -> 2.18.1, zstandard 0.25.0 -> 0.26.0;
  the rest of the lock refresh is transitive patch releases.
- **Tooling:** ruff 0.17.7, pre-commit ruff rev v0.17.7. camoufox 0.5.9 with
  Camoufox browser 158.0.1-beta.41 is unchanged.

### Held back

- **crawl4ai 0.9.6** and **Scrapling 0.5.2 / 0.5.3** need `playwright>=1.64.1`;
  camoufox 0.5.9 needs `playwright<1.63` (0.5.10b3 still does). They stay on
  0.9.5 and 0.5.1 until camoufox lifts its cap.
- **httpx 0.29.0:** browser-use 0.13.14 pins httpx 0.28.1 exactly.
- **pydantic-settings 2.16.4, pydantic 2.14.4:** browser-use 0.13.14 pins
  pydantic-settings 2.15.0 and pydantic 2.13.5 exactly.
- **browser-use 1.0.12 (cap `<0.14`):** its model writes Python cells run in a
  REPL subprocess that browser-use itself calls "not a sandbox", so hostile
  scraped pages could steer code execution; there is no action-only mode, so
  no sandbox. `Agent.run()` rejects `on_step_end`, and `ChatOllama` is
  removed.
- **mcp (cap `<3`)** and **camoufox (cap `<0.6`):** no release exists outside
  either cap.

### Security

- **orjson 3.13.0 (PYSEC-2026-4403, -4404, -4405, -4406):** pip-audit ignores
  these four in CI. orjson arrives only through camoufox, fpgen and Scrapling,
  scrapper-tool never imports it, and 3.13.0 is the latest release with no fix
  published. 4.7.1 shipped the same orjson. Drop the ignores when a fixed
  orjson ships.
- **pillow 13.0.0 (CVE-2026-137940, GHSA-rr9w-vmjp-9cg9):** ignored in CI the
  same way. The bug is in `ImageMath` integer division and modulo; scrapper-tool
  uses only `PIL.Image`. 13.0.0 is the latest release with no fix published,
  and 4.7.1 shipped the same pillow. Drop the ignore when a fixed pillow ships.

## [4.7.1] - 2026-12-05

### Changed

- **Dependencies and image:** unchanged from 4.7.0; only the package version
  moves. Ladder unchanged: chrome152 stays the head. camoufox 0.5.9 with
  Camoufox browser 158.0.1-beta.41 is unchanged. crawl4ai stays on 0.9.5.

### Fixed

- **`doctor`:** a missing optional `[cookies]` extra no longer reports the
  install as `degraded` (exit `1`). The tier still shows `missing` with its fix
  hint, and `--require-tier cookies` still fails without it.

### Held back

Carried over from 4.7.0 and not re-checked: this release moves no
dependency.

- **crawl4ai 0.9.6** and **Scrapling 0.5.2** need `playwright>=1.64.1`;
  camoufox 0.5.9 needs `playwright<1.63`. They stay on 0.9.5 and 0.5.1 until
  camoufox lifts its cap.
- **httpx 0.29.0:** browser-use 0.13.14 pins httpx 0.28.1 exactly.
- **pydantic-settings 2.16.3, pydantic 2.14.4:** browser-use 0.13.14 pins
  pydantic-settings 2.15.0 and pydantic 2.13.5 exactly.
- **browser-use 1.0.9 (cap `<0.14`):** its model writes Python cells run in a
  REPL subprocess that browser-use itself calls "not a sandbox", so hostile
  scraped pages could steer code execution; there is no action-only mode, so
  no sandbox. `Agent.run()` rejects `on_step_end`, and `ChatOllama` is
  removed.
- **mcp (cap `<3`)** and **camoufox (cap `<0.6`):** no release exists outside
  either cap.
- **Camoufox browser 159.0-beta.43:** camoufox 0.5.9 pairs with
  158.0.1-beta.41; the CI pin stays.

## [4.7.0] - 2026-12-02

### Changed

- **Docker image:** both stages now run `python:3.14-slim-bookworm` (was 3.13),
  matching the only Python CI tests; the uv image tag moves from 0.5 to 0.13.
- **Dependencies:** lock refresh, transitive only. Notable: cryptography
  51.0.0, pyopenssl 26.5.1, lxml 6.2.1, openai 3.62.2, uvicorn 0.55.0,
  msgspec 0.23.0, httpx2/httpcore2 2.17.0, coverage 7.18.0; full list in the PR.
  crawl4ai stays on 0.9.5. Ladder unchanged: curl_cffi 0.17.0 is still the
  newest release, so there are no new impersonation profiles and chrome152
  stays the head (last live canary: 200 at tls.peet.ws/api/all and at
  yad2.co.il, recorded in 4.6.1).
- **Tooling:** pre-commit ruff v0.17.6 (equals the locked ruff) and
  pre-commit-hooks v6.0.0; setup-uv v10.4.1 in all workflows. camoufox 0.5.9
  with Camoufox browser 158.0.1-beta.41 is unchanged.

### Held back

- **crawl4ai 0.9.6** and **Scrapling 0.5.2** need `playwright>=1.64.1`;
  camoufox 0.5.9 needs `playwright<1.63`. They stay on 0.9.5 and 0.5.1 until
  camoufox lifts its cap.
- **httpx 0.29.0:** browser-use 0.13.14 pins httpx 0.28.1 exactly.
- **pydantic-settings 2.16.3, pydantic 2.14.4:** browser-use 0.13.14 pins
  pydantic-settings 2.15.0 and pydantic 2.13.5 exactly.
- **browser-use 1.0.9 (cap `<0.14`):** its model writes Python cells run in a
  REPL subprocess that browser-use itself calls "not a sandbox", so hostile
  scraped pages could steer code execution; there is no action-only mode, so
  no sandbox. `Agent.run()` rejects `on_step_end`, and `ChatOllama` is
  removed.
- **mcp (cap `<3`)** and **camoufox (cap `<0.6`):** no release exists outside
  either cap.
- **Camoufox browser 159.0-beta.43:** camoufox 0.5.9 pairs with
  158.0.1-beta.41; the CI pin stays.

## [4.6.1] - 2026-11-28

### Changed

- **Dependencies:** lock refresh, transitive only. Notable: certifi
  2026.11.20, lxml 6.2.0, fastapi 0.165.0, openai 3.60.0, huggingface-hub
  2.5.0, pypdf 7.2.0, selenium 4.54.0, pyyaml 6.0.4; full list in the PR.
  Ladder unchanged: curl_cffi 0.17.0 is still the newest release, so there
  are no new impersonation profiles. Live canary: chrome152 returned 200 at
  tls.peet.ws/api/all and at yad2.co.il.

### Held back

- **crawl4ai 0.9.6** needs `playwright>=1.64.1`; camoufox 0.5.9 needs
  `playwright<1.63`. Stays on 0.9.5 until camoufox lifts its cap.
- **httpx 0.29.0, pydantic-settings 2.16.3, pydantic 2.14:** browser-use
  0.13.14 pins httpx 0.28.1 and pydantic-settings 2.15.0 exactly. browser-use
  1.x stays skipped (rewrite, cloud-first).
- **Camoufox browser 159.0-beta.43:** camoufox 0.5.9 pairs with
  158.0.1-beta.41; the CI pin stays.

## [4.6.0] - 2026-11-14

### Fixed

- **Tier d (Scrapling) ignored every option we gave it, cookies included.**
  `hostile_client` built `StealthyFetcher(headless=, block_resources=, cookies=)`
  as an instance. Scrapling has made that constructor a warning-only no-op
  since 0.3, so every tier-d fetch ran on Scrapling defaults, without the
  caller's session, and without our timeout, while `cookies_applied` still
  listed `d`. All options now ride on each `StealthyFetcher.async_fetch` call.
  Live check at httpbin.org/cookies: 4.5.1 drops the cookie, 4.6.0 sends it.
  The unit fakes had a working constructor, which is why the suite missed it;
  they now mirror the real API, and a contract test checks the installed
  Scrapling accepts every key we send.
- **doctor reported `geoip2: False` on a working Camoufox 0.5.9 install** and
  suggested `pip install geoip2`. Camoufox 0.5.9 moved its `[geoip]` extra to
  `maxminddb`; either module now counts, and the hint installs
  `camoufox[geoip]`.
- **doctor judged tier d by a Firefox binary.** Scrapling 0.5 runs Patchright
  Chromium only; the probe and the fix hint (`patchright install chromium`)
  follow it.

### Changed

- **Impersonation ladder refreshed for curl_cffi 0.17.0:**
  `chrome152 -> chrome150 -> safari270 -> firefox155 -> chrome133a`
  (was `chrome150 -> chrome146 -> safari2601 -> firefox147 -> chrome133a`).
  Every rung probed live at tls.peet.ws/api/all: all 200, UA versions
  Chrome/152, Chrome/150, Version/27.0, Firefox/155. chrome152's JA4
  (`t13d1517h2_8daaf6152771_cb7bf5808d99`) differs from chrome150's, so the
  first two rungs are a real TLS rotation; chrome151 was skipped because its
  JA4 equals chrome150's. The single-shot `use_curl_cffi=True` default moved
  to chrome152 too, with a test tying it to the ladder's first rung.
- **Dependencies:** Scrapling 0.5.1, curl-cffi 0.17.0 (floor raised),
  camoufox 0.5.9, patchright 1.64.4, crawl4ai 0.9.5, fastapi 0.162.7,
  browser-use 0.13.14 (floor raised; a plain upgrade slid it back to 0.13.9),
  plus routine bumps. pip-audit clean.

### Not taken

- **browser-use 1.0.** It keeps local browsers over CDP and reaches Ollama
  through `ChatOpenAI(base_url=...)`, but it removes the `on_step_end` hook
  that our captcha solver and behaviour shaping run on between agent steps,
  removes `max_actions_per_step`, and replaces the action loop with the model
  writing Python that runs as the local user. Staying on 0.13 until E2 is
  redesigned for it.

### Upgrade note

- patchright 1.64 needs Chromium build 1248: run `patchright install chromium`
  (doctor says so when it is missing).

## [4.5.1] - 2026-10-03

### Fixed

- **AWS WAF detection loses the `gokuProps` triple under Camoufox beta.29+.**
  This answers the open question from 3.0.0 and 4.5.0. It is a real
  detection regression, not a `set_content` timing artefact, and it hit
  production images too. From beta.29, Camoufox runs `page.evaluate` in an
  isolated JS world: the DOM is shared, but globals the page defines are
  not. So `window.gokuProps` read `undefined` even after the inline script
  had run. Measured directly: the same script's DOM write was visible, and
  its global was not. The detector now also parses the triple out of the
  inline `<script>` source, which is part of the DOM and visible from any
  world. The `_KNOWN_BROKEN` tolerance from 4.5.0 is gone, and a new case
  covers the shape live AWS WAF pages serve, with JSON-quoted keys and no
  awswaf `<script src>`.

  Not taken: launching with `main_world_eval=True`. That makes our own
  evaluation visible to the page, which a stealth browser cannot afford.

- **The same isolated world broke two more things.** I audited every script
  passed to `evaluate` for page-global reads, and found two:
  - **GeeTest went undetected** on pages where the only sign was the
    `initGeetest*` globals, and its key and nonce fallbacks (`__geetest_config`,
    `gtConfig`) were always empty. The loader's `<script src>` and the inline
    init call now count as the same signal the global gave. The config is
    parsed from inline source through the same helper as `gokuProps`.
  - **Image captchas never got their image.** `_IMAGE_B64_JS` walked a
    `Uint8Array`, and Firefox forbids reading TypedArray data across the
    isolated-world boundary. Every call threw, `_fetch_image_b64` logged a
    warning and returned `""`, and the image tier could not run. It now uses
    `FileReader.readAsDataURL`, which hands back a plain string. I checked
    that the page's cookies are still sent.

  Injection, token readback, the slider canvas grab and scrolling are only
  DOM reads and writes, and are unaffected. Each fix has a real-browser case
  that fails against the 4.5.0 code.

### Changed

- **Lock refreshed against releases since 4.5.0:** selectolax 0.4.13 -> 1.0.0,
  mcp 2.2.0 -> 2.3.0, plus markupsafe, trimesh and ast-serialize patches. CI's
  `astral-sh/setup-uv` action is bumped 10.0.1 -> 10.2.0. selectolax 1.0 is a
  new major version, but the Lexbor API we use is unchanged and the full suite
  passes on it. Its stubs now type `css_first` as returning `None` on a miss, so
  three `type: ignore[unreachable]` comments in Pattern C and a cast in the CSS
  extractor were removed rather than left as suppressions that suppress
  nothing.

## [4.5.0] - 2026-10-03

### Changed

- **Browser stack brought current: scrapling 0.3.11 -> 0.4.15, playwright
  1.58 -> 1.62, patchright 1.62.3 -> 1.63.0, camoufox 0.5.5 -> 0.5.6, crawl4ai
  0.9.3 -> 0.9.4.** The holdback was browser-use 0.13's exact
  `anyio==4.12.1` pin against scrapling 0.4.15's `anyio>=4.14`. A plain
  `uv lock --upgrade` was worse than nothing: it moved patchright *backwards*
  to 1.58.2. Lifted with an `anyio>=4.14` override, the same treatment as
  browser-use's other exact pins, and `[hostile]` now floors scrapling at
  0.4.15 so a re-lock cannot slide back onto the 0.3 line. Routine patch and
  minor bumps across the rest of the lock come along with it.

- **CI's Camoufox browser pin moved from `152.0.4-beta.28` to `beta.31`.**
  Forced, not chosen: Playwright 1.61+ changed the viewport protocol, and
  camoufox 0.5.6 will not launch a build older than `beta.30` under it. That
  rules out the last build where the aws-waf `gokuProps` triple was detected
  (see the 3.0.0 notes). `test_detection_js_against_real_markup` now tolerates
  exactly those three mismatches through `_KNOWN_BROKEN`. Any other mismatch
  still fails, and so does the triple coming back. The open question from
  before still stands: is this a `set_content` timing artefact or a real
  detection regression? CI now runs the same build production does.

## [4.4.0] - 2026-09-10

E2 could report a win on a run its own judge had failed. 4.3.1 fixed that shape
for the render tier; this is the same shape one tier up, plus the two reads that
let it stay invisible.

### Fixed

- **A judge verdict of FAIL was reported as an E2 win.** `blocked` was derived
  from step *errors* alone, and a Cloudflare Turnstile wall produces none: the
  agent navigates cleanly, looks at ten screenshots of a "Verify you are human"
  page, and finishes by declaring failure. So `errors()` was empty, the tier
  returned `blocked=False`, and the domain policy learned `best_tier=e2` with
  `e2_wins=1`. Every later request to that domain was pre-routed to a
  nine-minute tier that returns the wall, skipping the sub-second tiers that
  would have said "blocked" immediately. Measured on amayama.com: 533.6 s, agent
  log `Agent was blocked by a captcha`, `Judge Verdict: FAIL`, payload
  `blocked=False` beside `challenge_detected=cloudflare`.

  browser-use has exposed `judgement()`, `is_validated()` and `is_successful()`
  the whole time and none were read. They are now, and the taxonomy is kept:
  a FAIL that names a wall is `blocked` (422, chargeable to the vendor); a FAIL
  that names none is a `no_signal` failure (ours, not theirs). Reading a run's
  own words for evidence is confined to runs that already declared themselves
  failed -- on a successful extraction the same scan condemns any page carrying
  an ordinary reCAPTCHA footer, which is the 2-day regression fixed earlier and
  is now pinned from both sides.

- **The E2 escalation-log row was hardcoded `won` / `ok`.** Every non-raising
  return wrote that, so the log could contradict the policy write three lines
  above it, and did.

- **E2's `url` always echoed the request.** `_final_url` read `.url` /
  `.final_url` on the history item; browser-use keeps the location on
  `.state.url` and has never had either attribute, so the read returned None on
  every run and the caller fell back to the requested URL. A caller checking
  `requested_url != url` to spot a redirect onto a challenge page could never
  see one. Same defect class as the `total_input_tokens` read fixed earlier --
  and the test fake carried the same invented attribute, which is why the suite
  stayed green through both.

- **A tier that returned no content could still be learned as the best route.**
  `_record_policy` gated on `blocked` alone. It now also declines an
  unstructured payload, which its own docstring ("remember which tier reached
  content") already implied. A/B/C and D are unaffected -- they return only
  after their classifier has accepted the page.

### Changed

- **`block_evidence` names the vendor when a message names it.** The signature
  table is built for scanning documents, where a bare "cloudflare" is footer
  furniture rather than evidence; in prose it is the most useful word in the
  sentence, and the answer used to degrade to the generic "challenge". Applies
  to messages only -- exception strings, step errors, a judge's failure reason.
  Document scanning is unchanged and pinned against leakage.

### Added

- `AgentResult.succeeded` (`bool | None`) -- did the run accomplish its task,
  as distinct from whether the vendor stopped us. `None` means nothing reported
  either way: E1 on every call, E2 on a run that never reached `done`.
  Schema-valid JSON from a run with `succeeded=False` is reported
  `is_structured=false` -- it is a well-formed guess, not a payload.

## [4.3.1] - 2026-09-05

### Fixed

- **The render tier returned a bot wall as a clean win.** The backend loop
  classified every attempt and then discarded the answer whenever there was
  nothing left to try -- `is_last` was meant to end the *search* and also ended
  the *verdict*. So whichever engine went second won by going second, and with a
  single candidate (an explicit `browser=`, or a cap of 1) the wall check never
  ran at all. Reported on amayama.com: Camoufox correctly called the Cloudflare
  wall, Patchright returned the same wall, and that became a success with
  `blocked=False` and `challenge_detected=None`. Closes #32.

  Three further symptoms resolve with it, because each keys off that payload.
  `_record_policy` gates on `blocked`, so it learned `best_tier=render` from an
  interstitial -- three observations later every request was pre-routed to the
  tier that returns walls, `challenge_vendor` stayed null and E2 was never
  attempted. The clearance profile that had landed on the wall had its TTL
  renewed. And the cascade stopped climbing.

  The suite could not catch this: the existing "every backend walled" test
  passed because its fixture carries nothing extractable, so `no_signal`
  rejected the page first and did the wall's job by accident. Callers whose
  accept rule a wall satisfies -- `mode="fetch"` accepts every page by
  definition -- walked straight through. The new fixtures defeat that accident
  from both sides.

### Changed

- **Wall evidence is graded where it can overrule a page.** An identified vendor,
  a redirect onto a challenge or a host-titled wall rejects whatever else the
  body holds. `unknown` -- inferred from a block status on a small body -- is an
  argument from absence, and now defers to the page when the page has content,
  because store.mopar.com serves a genuine rendered DOM under HTTP 403 and that
  is the case the render tier exists for.

## [4.3.0] - 2026-09-05

Two reports that were confidently wrong. 4.2.0 was about detectors that missed a
wall; this is about the layer above them stating a conclusion it had not earned.

### Fixed

- **The live canary called a third-party outage a fingerprinting event.** It
  failed five times in twelve weekly runs and every one of those filed an issue
  advising that an impersonation profile had probably been burned. None had
  been: `httpbin.org` was overloaded, the profiles timed out or got 503s, and
  nothing ever looked at us to judge us. `_ROTATE_STATUS_CODES` treats 503 like
  403, which is correct inside the ladder -- Cloudflare serves challenges that
  way and rotating costs one request -- and wrong in a canary, whose whole job is
  to answer *why*. Closes #16.
- **A truncated model reply was read as a verdict.** `wall_vision._parse`
  substring-scanned whatever came back, and when a reasoning model runs out of
  budget `_extract_message_text` surfaces its partial thinking -- which restates
  the task, and so contains the very words the parser looks for. Measured against
  the local 27B on a page it calls WALL at full budget: at a 30-token budget the
  parser reported `PAGE`. A wall read as content is precisely the failure this
  detector exists to prevent. A reply now counts only if it *is* a verdict -- at
  most 40 characters, naming exactly one of the three -- and anything else is no
  opinion, which costs a markup-only verdict and nothing more.

  Found by reading affiliate-service#32, which hit the same class of bug from the
  other end: a token ceiling truncated every grounded response and the parser
  mined the wreckage instead of rejecting it.

### Added

- **A `verdict` on the canary report**, carrying the distinction the exit code
  could not: `ok`, `degraded`, `blocked`, `unreachable`. It is in the JSON, the
  text output and the auto-filed issue, which now leads with what the failure is
  *not*.

### Changed

- **The ladder canary targets `example.org`.** A verdict alone does not close
  #16 -- an overloaded origin returning 503 *is* answering, and from a body that
  never arrived no logic can tell that from a challenge. Only a target that does
  not 503 under load can. Deliberately not `example.com`, which the smoke job
  uses as its control; pointing both at one host would collapse the control into
  the experiment.
- **`unreachable` and `degraded` exit 0.** A third-party outage is not our alarm,
  and neither is one profile being refused while another still wins -- that is
  the ladder working as designed, and the early warning this tool was written to
  give. Only `blocked` fails the build.

## [4.2.0] - 2026-09-04

Detection and clearing, rebuilt after research rather than patched again. Three
times a new kind of wall had been met with a new hand-written detector, and twice
that detector was then forgotten somewhere it mattered.

### Fixed

- **Three of seven gates were two detectors behind**, and had been since 4.1.0
  shipped. Proxy health was marking a burned IP healthy after walking into a wall
  (so it stayed in rotation to burn the next request), the MCP surface was blind
  to both walls found that month, and the captcha DOM probe could not see the
  wall it exists to clear. `classify_wall` is now the only verdict, and a guard
  test fails if any module outside `_challenge` reaches around it.
- **The Turnstile capability probe named a module that does not exist.** It
  looked for `theyka`, the upstream project's name; the distribution is
  `turnstile-solver` and it ships `turnstile_solver`, pulled in by `[full]` and
  present all along. The matrix reported Cloudflare's captcha as settle-only on
  installs that had the solver -- a report that under-claims sends an operator
  shopping for a key they do not need.
- **A solve was believed rather than verified.** The in-page recheck asks a DOM
  widget probe, which cannot see any of the walls that motivated this work. A
  solve now has to survive re-reading the document through the full verdict, a
  check that the page changed at all, and -- where a model exists -- looking at
  it. A false clear stops the cascade escalating and hands back an interstitial.

### Added

- **Vision as a second opinion on rendered pages.** Measured before being
  trusted: markup scores 6/6 on the labelled corpus and the model scores 2
  correct, 3 abstentions and 1 miss, so the model is NOT the primary detector and
  never overrides markup. It is asked only where markup found no signature --
  precisely where a signature must fail -- and the argument for it is
  generalisation, not accuracy: it identified the reported host-titled
  interstitial cold, from a prompt naming no vendor, class or phrase.

  `BLANK` is a first-class verdict. Three of six fixtures painted nothing at all,
  because a JS-driven wall and an unhydrated app shell are the same blank frame;
  a binary prompt was confidently wrong on all three. The render tier is now a
  loop that waits for paint and asks again.
- **Per-domain clearance profiles.** Clearing a wall is the most expensive thing
  this tool does (~70 s for a local vision solve) and the cookie it bought was
  discarded when the browser closed. Kept for ~30 minutes per domain, `0700`
  under the user's cache, deleted when stale. Identity is the gate: never reused
  for a request carrying caller cookies, because that request is acting as
  somebody and the worst case of a successful read is impersonating them.
- **A captcha capability matrix** in `/capabilities` and `doctor`, computed from
  the installed cascade. `recaptcha-v3` is reported unsolvable rather than as a
  gap -- invisible and score-based, so no key helps and listing it as a gap would
  imply one would.
- **A labelled detection corpus, scored every run.** Precision and recall over
  every fixture, with the unhydrated shell pinned as a hard negative. Three
  detectors had been merged on a green suite that could not go red, because
  nothing asked what a new rule did to the older pages.

### Changed

- `SCRAPPER_TOOL_VISION_WALL_DETECT`, `SCRAPPER_TOOL_CLEARANCE_REUSE`,
  `SCRAPPER_TOOL_CLEARANCE_TTL_S` and `SCRAPPER_TOOL_CLEARANCE_DIR` are new. Every
  one defaults to the accurate behaviour and can be switched off; with no model
  at all, markup still scores 6/6 and nothing breaks.

## [4.1.0] - 2026-09-02

Three issues filed from one 2.1.0/3.0.0 -> 4.0.0 upgrade, plus a contract bug of
our own that the same reporter caught. All four are fixes; the bump is a minor
rather than a patch because the `curl-cffi` floor moves and `AgentResult` gains a
public field.

### Fixed

- **The ladder ended the walk on a profile this runtime cannot execute** (#31).
  `IMPERSONATE_LADDER` leads with `chrome150`, the pin was `curl-cffi>=0.7`, and
  chrome150 only exists from 0.16.x -- so an ordinary install could satisfy the
  pin and fail on rung one. curl_cffi reports an unknown profile as a *transport*
  error, indistinguishable at the type level from a refused connection, so the
  ladder retried the identical impossible call three times and gave up without
  ever trying chrome146. The visible outcome was "all profiles failed", i.e. a
  vendor blocking every request from this host.

  Unsupported rungs are now skipped before any request is issued, and the probe
  **fails open**: if curl_cffi ever stops exposing its profile list, every profile
  is treated as supported, because refusing what we cannot verify would turn an
  introspection change into a total outage. When *every* rung is unsupported the
  result is now a `ConfigurationError` saying no request was issued and this is
  not a block -- previously it claimed "All N ladder profiles returned 403/503",
  naming a status nothing had returned.
- **E1 reported `blocked=True` on pages it had successfully extracted** (#30).
  Crawl4AI returns `success=False` for a document the anti-bot 403'd and
  JavaScript then rendered, and its message names the vendor; E1 judged on that
  message. Same shape as the E2 bug fixed in 3.2.0, reached by a different route.
  Only a run that produced no extracted *data* can now be blocked -- data, not
  body, because a challenge page has a body too and treating any non-empty one as
  success would let a wall through as content.
- **`blocked=True` could name no evidence**, contradicting what `/capabilities`
  promises about it. `block_evidence` now returns *what* indicates a block rather
  than merely whether one does, `looks_like_block_message` is reimplemented on top
  of it so the two cannot drift, and both E tiers carry the evidence out. At the
  single payload exit a block with no named cause is recovered from the error text
  or, failing that, **withdrawn and logged** -- safe in that direction only
  because the tiers now judge on outcome rather than prose.
- **A Cloudflare interstitial no detector could see** (#29), returned as a clean
  success -- so a consumer recorded "walked it, found nothing" for a page it never
  saw, which in a catalog is indistinguishable from an empty category. It beat
  both heuristics in opposite directions: no challenge vocabulary at all, and at
  ~29 KB far too *large* for every small-body gate. `looks_like_host_titled_wall`
  catches a document whose only heading is its own hostname and which says nothing
  else, measured on **visible text rather than bytes** so padding with inline
  script cannot hide it. Structured data vetoes it outright.
- **`/capabilities` described `solve_cloudflare` as a plain boolean** defaulting
  to `false`, while the field is `bool | Literal["auto"]` defaulting to `"auto"` --
  wrong in both halves, in the endpoint whose purpose is to state the contract.
  Three tests now check that block against the model rather than against a second
  hand-written list.

### Added

- **`AgentResult.challenge_vendor`** -- what made a tier say `blocked`, so the
  claim is checkable rather than merely asserted.
- **`challenge_detected: "host_titled_wall"`**, the new evidence value.

### Changed

- **`curl-cffi` floor raised to `>=0.16.2`**, set by the ladder rather than by the
  API surface we call. A test asserts every shipped rung is executable by the
  installed curl_cffi, so promoting a newer profile without moving the floor fails
  in CI rather than in a consumer's logs.

## [4.0.0] - 2026-08-30

A second field report, from the same harvest. Its headline is the exact inverse
of the last one: 3.2.0 fixed `blocked=True` on pages full of data, and this fixes
`blocked=False` on a captcha. They are one defect seen from opposite sides -- a
verdict asserted without evidence, in a field that conflates "the vendor refused
us" with "we did not manage it".

### Added

- **`scrapper-tool diagnose <url>`.** Fetches one page with every impersonation
  profile and a couple of URL variants, then prints a verdict: `wrong_url`,
  `reachable`, `challenged` or `unreachable`. Built because two of the five
  reported symptoms were wrong paths read as vendor hostility, and a 404 and a
  wall are indistinguishable once you have decided a vendor is hostile. Obeys
  the URL guard; exit 0 when reachable, 1 otherwise.
- **`requested_url` and `egress` on every result.** A vendor served the host
  74 KB of clean HTML and handed the container a captcha, in the same minute from
  the same machine; nothing in the result named the difference, so one symptom
  read first as "the vendor is hostile" and then as "the sidecar is broken".
  Proxy credentials are redacted.
- **`PatternFailed` (HTTP 502) in the error taxonomy**, carrying `pattern`,
  `reason` and `vendor_hostile`.
- **`/capabilities` now publishes the error contract and the result fields**, so
  a client can learn the 422/502 split without reading prose.

### Fixed

- **A captcha could be returned as a successful fetch.** `mode="fetch"` followed
  a redirect onto `/captcha.html`, returned 4,419 bytes of challenge, and
  reported `blocked=False` with `challenge_detected=None`. The classifier only
  recognises a wall by vendor signature or by a titleless script-only shell, and
  an ordinary-looking captcha page is neither -- verified: a 4,223-byte page with
  a title and visible text returns `is_interstitial -> None` and
  `has_real_content -> True`.

  The evidence it missed was in the URL. `landed_on_challenge` compares the
  requested path against the final one, and is deliberately narrow: a differing
  URL is never on its own enough, because scheme upgrades, trailing slashes,
  canonical hosts and locale prefixes are all ordinary. It fires on a named
  challenge path, or on a changed path with a small body that asks in words for
  a human.

  This also silently disabled 3.2.0's captcha solver, which is gated on
  `is_interstitial(...) is not None` -- a wall the classifier could not see never
  reached the solver that could have cleared it. Both now work.
- **Our failures no longer speak the vendor's language.** A Pattern D browser
  timeout, a missing extra and a classifier rejection were all raised as
  `AgentBlockedError` and arrived as `422 blocked`, which says the vendor beat
  us. They now raise `PatternFailed` -> `502`, and `blocked` is reserved for
  evidence. Only one of those two belongs in a per-vendor failure budget.
- **A/B/C's bytes are no longer thrown away.** A 200 that carried no extractable
  shape is a parse outcome, not a fetch failure -- a catalog index legitimately
  has no product offer in it. The body was already captured for the recipe
  learner; `intermediate_raw_text` simply never fell back to it, so the caller
  was told nothing about a page we were holding.
- **A test that passed or failed on machine uptime.** The vision-TTL test from
  3.2.0 patched `time.monotonic` to a fixed `10_000.0`; real monotonic is uptime,
  so once the host had been up longer than that the elapsed delta went negative
  and the cache never expired. It now drives the clock instead of sampling it.

### Changed

- **`blocked` is evidence-only, and that is consumer-visible.** A caller keying
  on `422` to mean "give up on this vendor" will now see `502` for failures that
  were always ours. That is the point of the change, and it is the reason this
  is a major bump rather than a minor one.

## [3.2.0] - 2026-08-29

Driven by a heavy consumer's field report after a ~180k-row harvest across five
vendors. The theme of that report was that **the ladder already knows more than
the caller does, and should act on it instead of asking** — a caller who has to
know what E2 is, or that Camoufox is Firefox, is a caller doing the tool's job.

### Added

- **Backend capabilities, and a second escalation axis.** Backends now declare
  `engine` and `cdp`, and the render tier retries a *walled* page on a different
  engine before the cascade pays for an LLM tier. Ordering is complementarity,
  not strength: measured on one target Camoufox got a clean HTTP 200 where
  Patchright earned a hard WAF block, and on another the reverse held. Capped by
  `SCRAPPER_TOOL_RENDER_MAX_BACKENDS` (default 2), and the winning backend is
  remembered per domain.
- **The captcha stack now reaches the render tier.** Settle, checkbox, slider,
  local vision and paid-token solving already existed but were reachable only
  from E1 and E2 — the two priciest tiers — despite the render tier holding the
  live Playwright page the solvers need. Gated on an already-detected challenge,
  so a page with no wall on it pays nothing.
- **`GET /skill` and the `skill://scrapper-tool` MCP resource.** The tool's own
  operating manual is now served over the wire. It previously reached only
  agents with the repository checked out, which is why one integration
  reverse-engineered the request flags from `/openapi.json` by hand and learned
  the valid browser backends from the text of an error message.
- **`DomainPolicy.best_backend`, `e2_attempts` and `e2_wins`**, so E2's cost is
  decided by what actually happened on a domain rather than by the caller.
- **`GET /capabilities`.** The valid browser backend names with their engine and
  CDP support, which cascade tiers are usable in this configuration, and the
  request flags that gate them. A client can now warn at startup that a tier is
  unreachable, rather than discovering it on the first hostile page. Those
  backend names appeared in no documentation: they were previously discoverable
  only from an enum embedded in an error message.

### Changed

- **`interactive` is tri-state and defaults to auto.** E2 now runs once the
  cheaper tiers are exhausted, unless the domain has failed it twice without ever
  winning. `true` forces it; `false` is the old default and still opts out. The
  old default made the caller classify the page, and because a gated E2 logged as
  an ordinary `skipped` step, a client that never forwarded the flag looked
  exactly like one whose pages did not need E2.
- **A declined tier logs `reason: "not_permitted"`**, distinct from the failure
  reasons. "We declined to run this" and "the vendor beat us" were previously
  indistinguishable in the escalation log, and only one is actionable.
- **E2 selects a CDP-capable backend instead of refusing.** `interactive` plus
  `SCRAPPER_TOOL_AGENT_BROWSER=camoufox` — two individually correct settings —
  used to be a hard 503, because browser-use attaches over CDP and Firefox
  dropped CDP. E2 now filters backends by capability, so the impossible
  combination cannot be constructed. D and E1 keep Camoufox, which is where its
  measured bypass advantage applies, and the substitution is reported in the
  escalation log. An explicit per-request `browser` still wins.

### Fixed

- **E2 reported `blocked=True` on pages that contained the data.** ``blocked``
  substring-scanned ``extracted_content`` and ``result_text`` — the text the
  agent had just *successfully extracted* — for "blocked" / "captcha" /
  "cloudflare" / "access denied". A standard reCAPTCHA footer notice matches on
  ``captcha`` (it is a substring of "reCAPTCHA"), and a "Performance & security
  by Cloudflare" footer matches on ``cloudflare``; both are ordinary furniture on
  perfectly good pages. So a successful extraction carrying correct data came
  back flagged as blocked — a consumer honouring the flag threw good data away.
  It is now judged on ``AgentHistoryList.errors()``, via the same
  ``looks_like_block_message`` detector E1 already used.

  Compounding it, the other half of the old expression,
  ``getattr(history, "blocked", False)``, read an attribute browser-use has never
  had. It was permanently ``False``, so the content scan was the *only* signal,
  while ``errors()`` sat unused the whole time.
- **`tokens_used` was always 0 for E2.** It read
  ``getattr(history, "total_input_tokens", 0)``, naming an attribute that does
  not exist on browser-use 0.13's ``AgentHistoryList``, so the default fired on
  every run regardless of model. That was read downstream as evidence that local
  inference is unmetered. Now read from ``history.usage.total_tokens``. The test
  fixture carried the same phantom field, which is how this stayed green.
- **The captcha vision tier could be silently off.** `get_vision_backend`
  trusted the model server's catalogue, and LM Studio advertises models it
  cannot load: verified live, two of three catalogued VLMs returned HTTP 400
  `Failed to load model` on every request. The resolver now reads each model's
  `state`, prefers loaded ones, and **verifies with a real image probe** before
  returning a backend, falling back to the next candidate and logging the
  substitution. A `None` — meaning no model could see — is now logged loudly
  rather than silently skipping the tier.
- **`record_e2_attempt` never records a losing tier as the best one.** Otherwise
  a single failed E2 would have made the next request on that domain skip every
  cheaper tier on the strength of a tier that failed.
- **`skills/` is now copied into the Docker image.** It was in the sdist but not
  the image, so every containerised deployment served a sidecar that could not
  explain itself.

## [3.1.1] - 2026-08-29

CI and documentation only. **No functional source change**: diffing `src/`,
`pyproject.toml` and `uv.lock` against the `v3.1.0` tag yields exactly three
lines, all of them the version string itself. No dependency moved and no
behaviour changed, so the installed package is equivalent to 3.1.0.

Cut as a patch release rather than by moving the `v3.1.0` tag. That tag is
published; moving it would also have re-fired the release workflows, and PyPI
refuses a duplicate version, so the run would have failed for nothing.

### Removed

- **The dead Codecov upload.** 3.1.0 reported it as fixed; the first CI run
  after that release disproved it. See the 3.1.0 entry below for the full
  history — three faults stacked, the last visible only in CI. Nothing in the
  repo consumed it (no badge, no `codecov.yml`), so it was removed rather than
  repaired. `--cov-fail-under=85` is and always was the actual gate, unchanged
  and still enforced in CI.

### Fixed

- `docs/PROGRESS.md` still described 3.1 as "landed on `main` and unreleased".
- The 3.1.0 CHANGELOG entry claimed coverage was uploading again. Corrected in
  place below rather than silently dropped, since that text shipped to PyPI.

---

## [3.1.0] - 2026-08-29

### Changed (MCP 2.x SDK migration)

Lifts the `mcp<2` cap deferred from 3.0.0. Planned in
`docs/research/2026-08-28-mcp-2x-migration-plan.md`.

| Change | What breaks |
|---|---|
| `mcp>=2.1.1,<3` in the `[agent]` extra | Consumers pinned to `mcp` 1.x cannot install this alongside it. 2.x is a hard requirement: there is no compatibility shim in either direction. |
| `_build_server()` no longer takes `host` / `port` | It is private, but anything calling it directly must move those to `run()`. SDK 2.x removed them from the server constructor and made them keyword arguments of the HTTP transports' runners. |

- **`_build_server` builds `mcp.server.mcpserver.MCPServer`** rather than
  `mcp.server.fastmcp.FastMCP`, and `main()` passes the bind address to
  `run()` for the two HTTP transports only. `run(transport="stdio")` discards
  unknown kwargs silently, so passing them unconditionally would also work
  — which is exactly why it is worth not doing.
- **The SDK import error now distinguishes a missing extra from a moved API.**
  `ModuleNotFoundError` is an `ImportError`, so a wrong module path was
  reported as "install the `[agent]` extra" and `main()` turned it into a clean
  exit 1 with no traceback — install instructions for a package that was
  already installed. That is how the 2.x rename first arrived.
- **`pydantic-settings` is now declared in `[llm-agent]`.** `browser-use`
  imports it without declaring it and had been riding on mcp 1.x's dependency
  on it; 2.x drops that, so `import browser_use` broke.

### Fixed

- **Both docker-compose MCP services now declare an entrypoint.** Neither did,
  so both inherited `scrapper-tool-serve` from the Dockerfile: the `stdio`
  service ran the REST sidecar with stdin attached (so the documented
  `docker compose run --rm -T scrapper-tool` spawn never spoke MCP), and
  `scrapper-tool-mcp-http` bound port 5792 while compose published 8000,
  leaving it permanently unhealthy and its `SCRAPPER_TOOL_MCP_*` environment
  read by nobody. `docs/docker.md` repeated the same false claim.
- **The e2e MCP clients work again.** The client SDK moved too:
  `streamablehttp_client` → `streamable_http_client`, now yielding a 2-tuple
  rather than 3.
- **MCP tests can fail.** They guarded on
  `importorskip("mcp.server.fastmcp")`, so an SDK API change skipped them
  instead of failing them, blaming an extra that was installed. They now guard
  on the `mcp` package. In `test_crawl_endpoints.py` the guard also sat at
  module level below two REST classes, so it took 13 unrelated `/map` and
  `/crawl` tests with it; it is now scoped to `TestMcpParity`.

### Added

- **`docs/mcp-tools.json`**, generated by `scripts/dump_mcp_tools.py`, with a
  drift test and a `mcp-tool-surface-check` CI job mirroring
  `openapi-spec-check`. The MCP surface had no drift guard, and it showed: the
  server grew `map_site` and `crawl_site` while the docs, the `instructions=`
  string the LLM reads, and both e2e scripts stayed at seven tools or fewer.
- `scripts/` is now covered by `ruff check` and `ruff format --check`.
- **Both e2e scripts now invoke all nine tools.** `auto_scrape`, `map_site` and
  `crawl_site` were advertised in `tools/list` and never called, so the
  nine-tool check proved advertising rather than function — and those were
  the worst three to miss: the two this migration found undocumented, plus the
  recommended first tool.
- **README has an "Use it as an MCP server" section**: install, client config,
  the nine tools, the HTTP/Docker alternatives, and how to verify. It is
  policed by the tool-surface guard like the other files that publish the list.
- **The tool-surface guard also checks the hand-written copies of the list**:
  the four docs that enumerate the surface, and both e2e scripts'
  `EXPECTED_TOOLS` sets. Snapshot-matches-code alone was not enough —
  measured by adding a tenth tool and regenerating the snapshot, which is what
  CI tells you to do: every test then passed with four stale lists in the tree.

### Fixed (CI)

- **The dead Codecov upload was removed rather than repaired.** It had been
  gated on `matrix.extras == 'dev,agent,http'`, a value the matrix stopped
  producing when it was trimmed, so the condition was never true and coverage
  was never uploaded. Fixing that exposed a second fault (the run emitted only
  `term-missing`, so there was no report file) and then a third, visible only
  in CI: Codecov rejects the upload without a repository token. Nothing in the
  repo consumed it either — no badge, no `codecov.yml`.

  Coverage is unaffected: `--cov-fail-under=85` is and always was the gate,
  and it runs identically on a laptop and in CI with no third party involved.
  An integration that reports success while silently uploading nothing is
  worse than no integration.

---

## [3.0.0] - 2026-08-27

The concept-adoption series planned in
`docs/research/2026-08-26-donsetch-concepts.md`, which audited a competing tool
against this one and ranked what was worth rebuilding. It began with the item
that was a live security hole rather than a missed optimisation, and grew to
take in the dependency tree, the impersonation ladder and the docs.

**A major bump because the wire behaviour and the defaults both changed.** The
work was developed as 2.2.x increments and that was the wrong framing: SemVer
says a changed default is not a patch, and five of these are.

| Change | What breaks |
|---|---|
| The target URL guard is **on by default** | Targets that previously fetched are now refused — private, loopback, link-local, cloud metadata, `file://`, and hostnames that *resolve* into private space. Allowlist with `SCRAPPER_TOOL_URL_GUARD_ALLOW`; do not disable the guard. |
| `captcha_vision_model` defaults to a model, not `None` | The grid tier no longer inherits the extraction model. Set the env var to empty to restore the old behaviour. |
| The ladder leads with `chrome150`, not `chrome146` | A different TLS fingerprint on every A/B/C request. Recipes and per-domain tier memory are unaffected; anything asserting on `winning_profile` is not. |
| The impersonated `User-Agent` is no longer overridden | Different bytes on the wire. Every impersonating request previously advertised `scrapper-tool/0.1` beside a Chrome handshake — see the ladder section for why that was a defect, not a feature. |
| `mcp` is capped `<2` | 2.x renamed `FastMCP` to `MCPServer`; consumers who resolved 2.x now get 1.x. The migration is planned as 3.1. |

Upgrading with none of those relevant to you should be a no-op: no public
signature was removed, and every new parameter is optional.

### Added (target URL guard)

- **A pre-flight target-URL guard (`scrapper_tool._urlguard`), on by default.**
  Until now nothing in this library validated a URL's host on any surface. Every
  public entry point takes a caller-supplied URL and fetches it, and the REST
  sidecar's API key is a no-op when unset while `docker-compose.yml` publishes
  its port on all interfaces — so a reachable sidecar was a general-purpose
  request forwarder aimed at whatever the caller named: `169.254.169.254` and
  the cloud credentials behind it, any RFC1918 host, anything on loopback.

  Refused: non-`http(s)` schemes; credentials in the authority
  (`https://expected.com@169.254.169.254/` reads as one host and fetches
  another); loopback, private, link-local, CGNAT, benchmark, multicast and
  reserved space; cloud-metadata endpoints by address *and* by name; special-use
  suffixes (`.local`, `.internal`, `.onion`, ...); and hostnames that **resolve**
  into any of the above, checked across every address returned — one public plus
  one private answer is a rebinding attack, not a misconfiguration.

  Two classes of bypass get explicit handling because the standard library does
  not cover them. `ipaddress.IPv4Address` *rejects* `2130706433`, `0x7f000001`,
  `0177.0.0.1` and `127.1`, so left alone they are treated as hostnames and
  handed to a resolver that maps every one of them to loopback; and
  `IPv6Address("::ffff:127.0.0.1").is_loopback` is **False**, so mapped, 6to4 and
  Teredo addresses pass every stdlib property. Both are normalised and
  re-classified.

  `.test`, `.invalid` and `.example` are deliberately **not** refused: they are
  reserved never to resolve, so they cannot reach private infrastructure, and
  `.test` is the TLD RFC 6761 sets aside for exactly the hermetic testing this
  repo's suite does.

  A DNS failure is **allowed**, not refused. A resolver blip must not become a
  403 that reads like a caller error — the fetch fails on its own with a
  transport error callers already handle. A guard that invents its own flakiness
  is a guard that gets switched off.

- **Per-hop enforcement on the httpx path** via `http.guarded_transport()`.
  A check at the call site cannot see where a `302` sends us, and every client
  here follows redirects — so `https://harmless.example/r?to=169.254.169.254`
  would defeat a call-site check entirely. httpx re-enters the transport once per
  hop, which makes that the only place on this path where every hop is visible.

- `dropped_by_guard` on `CrawlStats` and `MapResult`, surfaced on both
  surfaces' crawl and map responses. A refused *discovered* link is dropped and
  counted; the seed is the caller's own URL, so it raises instead of vanishing.
  Same reasoning as the existing `dropped_by_limit`: a count of what was not
  returned is the difference between a trustworthy inventory and a misleading one.

- `checks.url_guard` in `doctor` — `on` / `on (allowlist: n)` / `on (no DNS)` /
  `OFF`, with a fix line when disabled. Upper-case when off, following how
  `proxy_pool` already names an untrusted pool: not a fault the operator must
  fix, but a weakened-by-choice posture that should be impossible to miss.

- `UrlNotAllowed` in the exception hierarchy, carrying `reason` and `remedy`.
  Deliberately **not** `ConfigurationError` (that means local misconfiguration
  and maps to 503, telling every retry layer to back off and try again forever)
  and **not** `BlockedError` (that means "anti-bot walled us", maps to 422 with
  `blocked: true`, and would make a caller's escalation logic aim Pattern D at
  the refused host).

### Changed (target URL guard)

- **Behavior change: the guard is enabled by default.** Set
  `SCRAPPER_TOOL_URL_GUARD_ALLOW=<host-or-cidr>` to reach a legitimate internal
  target — that keeps the guard running for everything else — in preference to
  `SCRAPPER_TOOL_URL_GUARD=0`, which disables it wholesale and logs one loud
  warning per process. `SCRAPPER_TOOL_URL_GUARD_DNS=0` keeps the guard but skips
  resolution, for air-gapped or slow-resolver hosts.

- REST refusals return **403** `{"error": "url_not_allowed", "reason", "detail",
  "remedy"}`, matching the 403 the sidecar already returns when it declines to
  carry cookies for an unauthenticated caller — same meaning: the sidecar will
  not do this on your behalf. MCP tools, which never raise, return their normal
  payload shape as a superset with `error_code` and `remedy` added and `blocked`
  left `false`.

### Changed (impersonation ladder)

- **Ladder refreshed to `chrome150 -> chrome146 -> safari2601 -> firefox147 ->
  chrome133a`.** `curl_cffi` 0.16.2 added `chrome150` and `safari2601`; the
  ladder was still leading with `chrome146`, two Chrome releases behind, and
  `ladder.py`'s own docstring argues that impersonating a build nobody runs is
  itself a fingerprint.

  Every rung was probed live before promotion — a 200 from `tls.peet.ws`, plus
  the reported UA version, because the numeric suffixes do not order themselves
  (`safari2601` is Version/26.0.1 against `safari260`'s 26.0). `chrome150` is
  distinguishable from `chrome146` at the TLS layer, not just in the UA: JA4
  extension hashes `806a8c22fdea` vs `d8a2da3f94cd`, so this is a real rotation
  rather than a version-number bump.

- **The impersonated User-Agent is no longer overwritten. This is the bigger
  fix.** Both `ladder._curl_cffi_session` and `vendor_client(use_curl_cffi=True)`
  layered the polite `scrapper-tool/0.1` UA on top of the headers `impersonate`
  installs, which *replaced* the browser one. Every impersonating request went
  out with a Chrome TLS handshake and a User-Agent naming the scraper — a
  self-identifying mismatch to anything that cross-checks the two, which is the
  first thing an anti-bot vendor does.

  Measured against `tls.peet.ws`: before, `ua=Mozilla/5.0 (compatible;
  scrapper-tool/0.1; ...)` alongside a Chrome JA4; after, `ua=Chrome/150.0.0.0`
  matching. `Accept-Language` was dropped for the same reason. The polite UA
  stays on the non-impersonating httpx path, where being honest is the intent.

- **The freshness guard's tolerance tightened from 4 to 2.**
  `test_ladder_leads_with_a_fresh_profile` exists to prompt exactly this bump and
  did not fire: `chrome150 - chrome146` is exactly 4, so it sat on its own
  boundary and stayed green while the staleness was found by hand instead.
  curl_cffi's chrome targets are sparse (136, 142, 145, 146, 150), so a window of
  4 spans whole releases — that is a blind spot, not a safety margin.

- Ladder-dependent tests now index `IMPERSONATE_LADDER` rather than naming a
  build. 22 tests broke on this bump purely because they hardcoded `chrome146`;
  what they actually assert is "the first rung wins" or "it falls through to the
  second", which is what they now say.

### Changed (captcha grid tier)

- **`captcha_vision_model` now defaults to `qwen3.8-27b-apex`** instead of `None`
  (which silently reused `model`). New `DEFAULT_CAPTCHA_VISION_MODEL` constant so
  the code, the docs, compose and the tests quote one string.

  The field has existed since 2.2.0 precisely because extraction and captcha
  grids are opposite jobs — its docstring records `google/gemma-4-e4b` at **0/5**
  on live reCAPTCHA and `qwen3-vl-8b` at **1/5**, against **4-5/5** for a ~27B on
  the identical pipeline, while that same gemma is the *fastest and most accurate*
  extractor measured. Defaulting to `None` meant the grid tier inherited whatever
  the operator picked for extraction, which is the one choice guaranteed to be
  wrong for it. The default now points at the class of model the measurements
  favour, and extraction is untouched.

  **Safe to leave pointing at a model a host cannot serve.** The grid tier is
  best-effort by construction: it returns an honest `False` and the cascade
  escalates past it, so a wrong value costs a diagnostic line, not a scrape.

  Set the env var to an **empty string** to go back to reusing `model`. Empty and
  unset deliberately mean different things now — unset takes the default, empty
  is how an operator says "one model is fine here" — so `or None` alone would
  have collapsed the only opt-out.

- **`doctor` reports `checks.captcha_vision_model`** — `<model> ok`,
  `<model> NOT AVAILABLE` (with a fix naming it), `(LLM unreachable)`,
  `(backend not probeable)`, `(probe failed)`, or `reuses model (<model>)`.

  Reported separately from the `e1` row because they use *different models*, so
  `e1 | ok` says nothing about whether the grid tier can see. And reported rather
  than left implicit because this tier fails quietly on purpose — without the
  line an operator discovers a missing VLM mid-solve instead of at install time.
  An unavailable vision model does **not** make the install `not_ready`: every
  other tier still works, and a machine without a 27B is not broken.

  Not a `REPORT_TIERS` entry: that tuple is the cascade ladder and it gates
  `--require-tier`; this is one model inside one tier.

- **Correction to the 2.2.0 entry above.** That release recorded
  *"`qwen/qwen3.6-27b` will not load on the test machine"*, which read as though
  the ~27B grid figures were untested. They were measured — on other hardware —
  and the `AgentConfig.captcha_vision_model` docstring has carried the 4-5/5
  number since. The 2.2.0 text is left as written (released entries are not
  edited); this is the correction.

### Added (closing the blind-SSRF window)

- **The render tier aborts page-initiated requests to refused hosts.** A rendered
  page can aim the browser at anything it names, so without a route an
  `<img src>`, `<iframe src>` or in-page `fetch()` at an internal address goes
  straight out — the render tier as an SSRF primitive driven by whoever controls
  the page. A `context.route` is now registered **before the first navigation**,
  for the same reason the cookie injection already is: the request that matters
  is the one `goto()` issues.

  Verified against a real Camoufox, not a mock: a page carrying an `<img>` at
  `169.254.169.254`, an `<iframe>` at `10.0.0.1` and a `fetch()` at `127.0.0.53`
  had all three aborted, and the page still rendered.

  The pattern is anchored on `^https?://` rather than `**/*`, because a
  catch-all also matches the internal `about:blank` navigation and aborting that
  strands the browser — a mistake this repo already made and measured once. And
  `resource_type == "document"` is deliberately **not** exempt: an `<iframe src>`
  *is* a document, so exempting documents waves through exactly the third-party
  frames worth stopping.

- **`SCRAPPER_TOOL_URL_GUARD_STRICT_REDIRECTS=1`** makes the curl_cffi ladder
  follow redirects in Python, vetting each hop **before** it is issued, instead
  of handing the chain to libcurl. Reproduces what libcurl gives free: 301/302/303
  downgrade a non-GET to GET and drop the body, 307/308 preserve both,
  `Authorization` is stripped cross-origin, and a hop ceiling replaces libcurl's.
  Cookies are not reimplemented — every hop reuses the same session, so libcurl's
  own jar keeps applying its domain scoping.

  **Still off by default**, but the fingerprint question it was gated on has now
  been measured, against `tls.peet.ws` on `chrome146`:

  | Signal | flag off | flag on |
  |---|---|---|
  | JA4 | `t13d1516h2_8daaf6152771_d8a2da3f94cd` | identical |
  | peetprint hash | `1d4ffe9b0e34acac0bd883fa7f79d7b5` | identical |
  | Akamai h2 hash | `52d84b11737d980aef856699f885ca86` | identical |
  | h2 header order | `sec-ch-ua, sec-ch-ua-mobile, sec-ch-ua-platform, ...` | identical |

  Measured on the **redirected hop itself**, not just a direct request — the hop
  is the only code path that differs, so fingerprinting a direct request would
  have proved nothing. JA3's hash varies run to run in *both* modes (3 distinct
  values in 3 samples each): that is GREASE randomisation, which is what real
  Chrome does, and establishing that baseline variance first is what makes the
  rest of the comparison meaningful rather than a false alarm.

  Behaviour also checked live: a single-hop and a 3-hop public chain both still
  complete, and against a local redirector pointing at the metadata endpoint the
  difference is stark — with the flag **off** libcurl connected to
  `169.254.169.254` three times (once per retry attempt, visible in the curl
  error), and with it **on** the hop was refused before being issued.

  Repeated across **four of the five ladder profiles** — `chrome146`,
  `chrome142`, `firefox147` and `safari260`, i.e. three different browser
  families — all identical off-versus-on. The JA4 values differ *between*
  profiles, which is what shows the comparison is sensitive enough to have
  caught a change rather than being trivially equal.

  That result is what the mechanism predicts: the loop calls `request()` on the
  *same* session, and impersonation is a session-level property, so the loop
  cannot reach the fingerprint whichever profile is loaded.

  Still opt-in, now for a narrower reason: this is one host and one target pair,
  so it has been *measured* but not *soaked* under real volume.

### Added (fully-closed configuration)

- **`SCRAPPER_TOOL_URL_GUARD_STRICT=1` refuses to run any tier that cannot vet
  its requests before issuing them.** Planned for 2.2.3 and dropped from it
  without being flagged; this closes that gap.

  Until now the guard's coverage was uneven and there was no way to opt out of
  the uneven part. The httpx path is vetted per hop, the curl_cffi ladder only
  with `..._STRICT_REDIRECTS`, and the browser and subprocess tiers not at all —
  so on those a redirect into private space is *issued* and only the body is
  withheld. Strict mode is the one configuration where that cannot happen,
  because the tiers that could do it stop running: `d`, `render`, `e1`, `e2`,
  `obscura`, and `ladder` unless per-hop vetting is also on.

  **It costs capability, deliberately.** On a hostile target A/B/C is all that
  remains and it is the tier such sites wall, so the scrape fails. Off by
  default because that is the operator's trade to make, not a default they meet
  mid-incident.

  Refusals raise `UrlNotAllowed` with `reason="uninterceptable_tier"` — the same
  exception a refused URL raises, so REST's 403 and the MCP envelope map it with
  no new wiring, and a caller sees the same thing either way: this request will
  not be made on your behalf. `doctor` names the refused tiers in
  `checks.url_guard` rather than just echoing the flag.

  Guarded at each real entry point (`request_with_ladder`, `render_html`,
  `hostile_client`, `agent_extract`, `agent_browse`, `batch_fetch`,
  `obscura_fetch`) and tested there, not only against the helper — a guard
  dropped during a refactor should fail a test rather than quietly restore the
  gap.

### Known limits

- **Playwright's `route` does not fire for navigation redirect hops** — measured,
  not assumed. Instrumented against a local redirector pointing at the metadata
  endpoint, the route handler saw the seed URL and nothing else, and the browser
  went on to attempt the metadata connection itself. So the render tier closes
  page-initiated SSRF but **not** redirect-based navigation SSRF; that is still
  caught only by the post-flight check on the final URL.

  Closing it would mean intercepting with `route.fetch(max_redirects=0)` and
  fulfilling each hop by hand, replacing a native browser fetch with a
  synthesised response — not a trade to make blind on the tier whose whole
  purpose is stealth. The limitation is asserted by a test so it cannot be
  quietly over-claimed later.

- **With `..._STRICT_REDIRECTS` off, and on Pattern D / E1 / E2 regardless, the
  ladder and the browser tiers are pre-flight and post-flight
  only.** libcurl follows redirects inside one `request()` call and exposes no
  per-hop hook, and the browser tiers own their own navigation, so a redirect
  into private space on those paths *does issue the request* — we can only
  refuse to return the body. That is blind SSRF, and it is not a safe residual:
  a state-changing GET has already happened, and the distinct error codes and
  timings we return make a serviceable internal port scanner. Closing it needs
  `allow_redirects=False` plus a hop loop of our own, which has to be proven not
  to disturb the impersonation fingerprint first. Tracked as the next increment;
  the per-path matrix is documented in `docs/SETTINGS.md`.

- DNS pinning (resolve once, then connect to the pinned address) would close the
  remaining resolve-then-connect race and is **rejected permanently**: it breaks
  TLS SNI, and with it the impersonation fingerprint Pattern A/B/C exists to
  protect.
### Changed (test hermeticity)

- **CI pins the Camoufox browser build.** `uv.lock` pins `camoufox==0.5.4` — the
  1.3 MB Python package — while the ~490 MB patched Firefox it drives is fetched
  separately at launch, and which build that is was declared nowhere. Commit
  `bcda42e` was green on 2026-08-15 and fails today with no code change (proven
  by re-running its own workflow), so something outside the repo moved. Pinned
  via `CAMOUFOX_BUILD` and cached, so the browser is a declared dependency and
  moving it is a reviewable edit. Production is unchanged: the Dockerfile still
  bakes the current build at image-build time, where a fresh fingerprint is
  worth more than a reproducible one.

  **Confirmed cause: browser build `152.0.4-beta.29`.** Under it,
  `window.gokuProps` is not visible to the AWS WAF detection JS by the time it
  runs, so the triple comes back empty and the falsy filter in
  `_detect_challenge_detail` drops it. Under `beta.28` the same test passes.
  Established by enforcing the pin end to end — `set`, `fetch` *naming the
  build*, then reading back `camoufox active` — because a pin that only records
  an intention is not evidence: bare `camoufox fetch` re-resolves the channel
  and had been silently reactivating `beta.29` one line after the pin.

  **This is a production exposure, not just a CI one.** The Dockerfile runs an
  unpinned `camoufox fetch` at image-build time, so any image built after
  2026-08-20 gets `beta.29` and loses the `gokuProps` triple — which AWS WAF
  solvers need and cannot reconstruct from the page URL. AWS WAF detection is
  degraded in those images. Deliberately not pinned here: production wants a
  current fingerprint, and that trade-off is a call to make explicitly rather
  than as a side effect of a CI fix. Whether it is a `set_content` timing
  artefact in the test or a real detection regression that would also affect
  production scraping of AWS WAF sites is the open question, and it should be
  answered before anyone trusts AWS WAF detection.

- **`test_detection_js_against_real_markup` moved to `tests/integration/`.** It
  launches a real browser, which `tests/unit/` ("fast, hermetic, no network")
  does not promise. The tier probe never caught it because it constructs
  `AsyncCamoufox` directly rather than going through a cascade tier. It now
  skips cleanly without the `[llm-agent]` extra instead of failing on the
  import.

- **`tests/unit/` now defends its own hermeticity instead of documenting it.**
  Two additions to `tests/conftest.py`:

  Pattern D is pinned off by default, the sibling `_disable_render_tier` was
  missing. D launches Scrapling's Playwright browser, so any test escalating
  past A/B/C was hermetic only while the `[hostile]` extra went uninstalled —
  green on a bare `--extra dev` sync, reaching the internet on the `[full]` CI
  row. The call sites had already voted: 37 unit tests turned the flag off by
  hand and 7 turned it on. The 7 opt-ins are unaffected.

  A tier probe, off by default and armed by `SCRAPPER_TOOL_TIER_PROBE=1` in the
  new `hermeticity` CI job, replaces the Pattern D / render / E1 / E2 entry
  points so any test that *reaches* one without faking it first fails the run
  and is named in the terminal summary — even when all its assertions passed.

  Blocking sockets in-process was considered and rejected: the lookups came
  from a Chromium subprocess, so it would not have caught this while implying
  it had.

### Fixed

- **A hard E1 failure aborted the cascade instead of handing off to E2.** A
  blocked E1 has always escalated, but a page that never loaded, a browser
  crash, or an unsolved captcha raised straight out of the cascade — so the rung
  below never got its turn on exactly the failures it exists to catch. Both
  cascades caught only `AgentBlockedError` around E1.

  E1 now hands off on any `AgentError`, and the existing `interactive` gate
  decides whether E2 is worth paying for. Applies to `http_server`
  `_do_scrape_e_tier` and the MCP `_continue_to_e_tier`.

  **`AgentLLMError` is deliberately exempt.** E2 drives the same LLM backend, so
  escalating fails identically and slower; an unreachable Ollama is a fault in
  the deployment rather than a property of the target, and it stays a **502
  `llm_unreachable`** saying so.

  Scoped to the `interactive=true` path. With `interactive=false` there is no
  rung below, so the failure still surfaces as itself — **500 `agent_error`**,
  not a block. A dead host is not a wall, and reporting it as one sends the
  caller hunting for an anti-bot problem they do not have. `mode="extract"` is
  likewise unchanged.

- **E1 scored a page that never loaded as a win.** A host that doesn't resolve,
  a refused connection, a navigation timeout — `/scrape` returned **200** for all
  of them, `pattern_used: "e1"`, `data: null`. A crawl counted those pages as
  `ok`, so `stats.failed` was 0 on a run where nothing was fetched.

  Crawl4AI does not raise for a navigation failure; it catches it and returns
  `success=False` with the reason in `error_message`. That bypassed the
  `except` block in `run_extract` that exists to classify exactly this, and
  `_crawl4ai_result_to_agent` folded the failure into `AgentResult.error` — a
  field documented as *recoverable* categories only, "hard failures raise an
  exception instead". Nothing downstream could tell the difference: both
  cascades accept E1 on `if not result.blocked`
  (`http_server._do_scrape_e_tier`, `mcp._auto_scrape_inner`), and
  `net::ERR_NAME_NOT_RESOLVED` matches none of the block signatures, so it read
  as a clean result.

  `run_extract` now raises `AgentError` when Crawl4AI reports an unsuccessful
  crawl that isn't a block. REST maps that to **500 `agent_error`**; a crawl
  records the page as failed with the navigation error attached. Fixed at the
  agent layer rather than in either cascade, because both had the same bug for
  the same reason.

  **A block is deliberately still returned rather than raised.** The cascade
  wants a blocked E1 as a value so it can hand back the partial content and the
  escalation log instead of a bare error — that path, and its `422`, are
  unchanged.

- **Three `tests/unit/` tests reached the real internet, and one of them
  passed only because of it.** `tests/conftest.py` states that `tests/unit/` is "fast,
  hermetic, no network". Three tests did not honour that, and the outcome of one
  of them was decided by which optional extras happened to be installed.

  `test_a_failing_page_does_not_fail_the_crawl` crawls a fixture site and asks
  for `https://site.test/missing`, which the stand-in ladder answers with a 404.
  A 404 does not stop the cascade, it escalates it — so the page went on to
  Pattern D (Scrapling drives a real Chromium) and then E1 (Crawl4AI does the
  same), both of which resolved `site.test` against real DNS. On a bare install
  both tiers raised at import and the page failed for the wrong reason. With
  `[full]` installed, D spent ~5 s on DNS retries and E1 then reported
  `net::ERR_NAME_NOT_RESOLVED` as a *non-blocked* result — which the cascade
  counts as an E1 win — so the page came back `ok`, the crawl reported zero
  failures, and the test failed. Both tiers are now pinned out of the test, so
  the failing page fails on the cascade exhausting rather than on the
  environment, and the assertion it exists for ("one bad page must not fail the
  crawl") is unchanged and now names the page that failed.

  `TestUnauthenticatedCookieGate`'s two non-403 cases drove the whole `/scrape`
  cascade with no stand-in ladder at all: a real curl-cffi fetch of
  `example.com`, which did not satisfy the classifier, followed by escalation
  into the browser tiers. Their assertion (`status_code != 403`) is loose enough
  that every one of those outcomes passed, so the leak was silent. They now
  serve a fixture page that A/B/C accepts, and never leave the first tier.

  No production code changed — this is a test-hermeticity fix.

- **`_VISION_MAX_TOKENS` is still 512, calibrated on a 4B model.** A 27B
  reasoning model spends far more of its budget before emitting content — 75
  reasoning tokens on a *1x1 pixel* in local testing — so a 3x3 grid with a real
  instruction may exhaust it. The existing fallback (`llm.py` surfaces
  `reasoning_content` and logs "raise max_tokens") keeps that legible rather than
  silent, and `_VISION_TIMEOUT_S`/`captcha_timeout_s` bound the same operation.
  Deliberately not adjusted by guesswork: the number should come from reading
  `usage.completion_tokens_details.reasoning_tokens` on a live grid solve.

- **`qwen3-vl:8b` vs a ~27B has not been re-measured on one machine.** The
  figures above come from different hosts, and a dedicated vision-language model
  may still beat a larger general one at grid localisation. The default follows
  the evidence that exists; a head-to-head belongs in `docs/research/`.

## [2.2.0] - 2026-08-15

Findings from the first live validation of 2.1.0 against real sites. PRs #25 and
#28 were built in a container with no general egress, so none of that code had
ever touched a live host — five bugs surfaced on first contact, one of them
silent data corruption. Full measurements in
`docs/research/2026-07-live-validation.md`.

### Fixed

- **`numpy` is now declared.** The slider solver imports it for the gap
  correlation, and it appeared in no dependency list — it was only ever present
  transitively via `crawl4ai`. Installs looked correctly specified while a
  `crawl4ai` release that dropped numpy would have broken slider solving with an
  `ImportError`. Declared in `[llm-agent]`, where it is a genuine runtime
  dependency, and in `[dev]`, which the lint job type-checks against.

- **A bot-walled HTTP 200 was scored as real content.** `dickssportinggoods.com`
  serves a 2.4 KB Akamai tile-challenge as **200**; the cascade accepted it as
  content and stopped escalating, handing the caller a wall. Rendering the same
  URL gives 330 KB.

  The reported root cause ("the `unknown` fallback is gated on `{403,503}`") was
  not the real one: the vendor-signature loop already ran regardless of status,
  so the wall was invisible because **no signature matched**. The gate is what
  rescued the 403 variants. Akamai's challenge-container ids are now signatures.

  The obvious signature is a trap and is deliberately *not* used: the Akamai
  sensor `<script src>` and the `sec-overlay` / `sec-container` pair appear on
  the wall **and on a perfectly good page from the same host** — three bodies
  captured live, with the TLS profile alone deciding which you get, are committed
  as `tests/fixtures/challenge/`. Matching those would flag every
  Akamai-protected page on the internet.

  `looks_like_content_free_shell` is the new net under an unsignatured 200 wall.
  "Small body, almost no visible text" does **not** work — it flags a legitimate
  SPA shell whose only text is a `<noscript>` line — so the discriminator is the
  `<title>`, with structured data (JSON-LD / microdata / Open Graph) as an
  explicit escape hatch, because a bot wall does not publish a schema.org
  Product.

- **Every browser binary probe was false on Windows and macOS.**
  `playwright_browsers_root()` returned the Linux default unconditionally, so the
  path did not exist and no glob was ever consulted — fixing the glob patterns
  alone would have changed nothing. The root is now platform-aware and the
  patterns cover Windows and macOS layouts.

  Camoufox additionally installs **outside** the Playwright root entirely, and
  the probe read `camoufox.path`, an attribute no release defines. It now uses
  `pkgman.launch_path()`. Consequence of the old behaviour: `doctor` reported
  `render: degraded` and told operators to run `camoufox fetch` when they
  already had, and the P2 e2e regression check silently SKIPped.

- **`is_vision_model()` returned False for every locally installed VLM**, so
  browse mode disabled vision on models that demonstrably see and E2 ran blind.
  Names do not encode modality reliably; the new `supports_vision()` asks the
  server (`/api/v0/models`) and falls back to the name heuristic only when the
  endpoint is absent, unreachable, or silent about the model.

### Added

- **All ten declared `CaptchaKind` values are now reachable and routable.**
  `_DETECT_JS` had three return paths, so `arkose`, `aws-waf`, `datadome`,
  `funcaptcha`, `geetest`, `image` and `recaptcha-v3` could not be produced by
  any automatic path — the paid tiers' advertised DataDome / AWS-WAF / FunCaptcha
  coverage was unreachable in practice.

  Detection alone was not enough. Two layers underneath were also broken, and
  neither had ever been exercised because nothing could reach them:
  `solve_on_page` never populated `extra` (DataDome needs a challenge URL, AWS
  WAF the `gokuProps` triple, GeeTest a nonce, an image captcha its pixels), and
  every kind was sent to the provider as `websiteKey` when CapSolver wants
  `websitePublicKey` / `captchaUrl` / `body` and 2Captcha wants
  `publickey` / `gt` / `body` — so those tasks would have been rejected by the
  API even with a correct kind and a valid key.

  `AutoCascadeSolver.supported` was hard-coded to the four free-tier kinds and
  now reports the union of its configured tiers, so a caller checking it no
  longer concludes a paid cascade cannot handle DataDome.

- **A widget-less JS interstitial now reaches the stealth tier.** A Cloudflare
  "Just a moment..." page is not a captcha, so detection correctly returns
  `None` — but the old code then returned immediately, meaning tier 0 was
  **never invoked** for the commonest wall on the web. It now settles and
  reloads (the mechanism that actually clears these) and re-reads the document
  rather than treating "no widget found" as proof the wall is gone.

- `tests/unit/test_captcha_detection_dom.py` runs the **real** detection JS in a
  real browser against 16 markup cases. The existing suite fed canned dicts to a
  fake page, so the detector itself was untested — which is how it shipped with
  three branches. Writing it caught two further bugs: `window.gokuProps`
  outlives its document (so keying AWS-WAF on its presence made every later page
  in that tab report `aws-waf`), and `new URL(relative, 'about:blank')` throws,
  which aborted the *entire* detection.

- **A free checkbox tier, ahead of the paid solvers.** reCAPTCHA v2 and hCaptcha
  both begin as a checkbox that frequently passes outright on a good stealth
  fingerprint. Nothing ever clicked it, and because
  `CamoufoxAutoSolver.supported` is `{"turnstile"}` those kinds skipped tier 0
  entirely and went straight to a paid solver — paying for challenges a click can
  clear.

- **A local-VLM image-grid solver** (`agent.backends.captcha_vision`) between the
  checkbox and the paid tier, plus the `complete_vision()` call path it needs —
  until now every `LLMBackend` method handed the model to another framework and
  nothing could simply ask a question about an image.

  It screenshots the grid rather than parsing it, because reCAPTCHA slices one
  image across the tiles by CSS and swaps individual tiles in for dynamic
  challenges while hCaptcha uses per-tile images; a screenshot is identical for
  all of them.

  **Measured, with reCAPTCHA's own verify button as ground truth:
  `google/gemma-4-e4b` solves 0/5, and `qwen/qwen3.6-27b` will not load on the
  test machine.** Replies parse cleanly but are wrong in a consistent way — some
  correct tiles plus a confident false positive — and reCAPTCHA is
  all-or-nothing. The tier is kept because it costs nothing when it fails and
  returns an honest `False` so the cascade escalates, and the plumbing serves a
  stronger model unchanged. **It is not a replacement for a paid solver on
  reCAPTCHA today.**

- **A slider solver for GeeTest and DataDome** (`agent.backends.captcha_slider`)
  that needs **no model at all**. A slider captcha is gap alignment, which has an
  exact answer, so it is geometry rather than perception. Where the un-notched
  background is available (GeeTest ships one) the gap is found by diffing —
  no threshold, no photo-dependent tuning; otherwise a border-pair heuristic
  falls back.

  Live: **3/14 (~20%) accepted** on GeeTest v3. Gap detection and dragging
  succeed **6/6** — what varies is whether the site believes the trajectory, so
  the drag is deliberately non-linear with overshoot, correction and jitter.

- **A solve's clearance is now kept.** `_harvest_cookies` was called from exactly
  one place — the render tier — so E1 and E2 discarded the credential the moment
  the browser closed, and the next tier re-fought the same wall. Solving is the
  most expensive thing either tier does (~70 s of local inference, or a paid API
  call). `AgentResult.cookies` carries it out, harvested at the consumer hook,
  which is the only point that knows a solve succeeded *and* still has a live
  page.

  Cross-run persistence needed no new mechanism and deliberately did not get one:
  `persist_browser_profile_dir` was already the sanctioned path. Verified end to
  end — run 1 starts with 0 cookies and solves; a second, fully separate browser
  from the same profile dir starts with the clearance already present.

- **A tracked live-target list** (`scripts/e2e/targets.yaml`, 39 targets) and a
  one-command runner (`scripts/e2e/run_targets.py --category …`), organised by
  what each target *exercises* rather than by vendor. Local-only by design —
  `tests/canary_targets.yaml` remains the CI-safe list and still contains no real
  vendor sites.

- **`docs/TESTING.md`** — every variant, the measured results, and per-finding
  reproduction commands.

### Fixed (captcha, cont.)

- **A solve was judged by the wrong signal.** `solve_on_page` returned `True`
  unconditionally after injecting a token, and the re-check asked "is the widget
  gone". A solved reCAPTCHA or hCaptcha *keeps* its widget — it turns green — so
  a real success read as a failure, while a foreign Turnstile token failing its
  environment check (the normal outcome, as that token is bound to the context
  that requested it) read as a success and stopped the cascade on a challenge
  still standing. Both now key off the response field, with widget-absence kept
  only for interstitials, which have none.

- **A served page was scored as a wall — the mirror of the headline bug, and
  costlier.** Measured on yad2.co.il: a rendered 3.3 MB page with 27 prices and
  730 listing elements carries `validate.perfdrive.com` at offset 11,766, because
  that is Radware's own script on a page that was *served*. The tail signature
  scan had no size guard, so **every successful scrape of a Radware / DataDome /
  PerimeterX site was reported blocked** — the cascade escalated past a tier that
  had already won, and `has_real_content` feeds proxy health, so each success told
  the pool to `mark_blocked` a proxy that had just done its job.

  Marker **position** is the discriminator, not body size. The head scan stays
  unbounded — a first attempt at this capped it by size and thereby accepted
  yad2's **118 KB** Radware wall as content, because Radware pads its wall with an
  enormous obfuscated JS payload. Both fixtures are committed; either alone admits
  a wrong rule.

- **The slider declined puzzles that were about to exist.** The canvas *elements*
  appear before they are painted, and reading them in that window is
  indistinguishable from "there is no puzzle". This looked exactly like flakiness
  and was what made the measured success rate swing between runs.

### Known limits

Unchanged and not fixable in code: a Cloudflare or DataDome **interstitial** is
an IP-reputation problem. Headless and headful returned byte-for-byte identical
responses on all four blocked sites, so the decision is made before any local
lever applies. Arkose/FunCaptcha detection is fixture-verified only —
`2captcha.com/demo/arkoselabs` serves no Arkose resources at all. No end-to-end
*solve* has been performed; the new kinds are verified as detected and correctly
routed, which is as far as it goes without a paid key.

Per-kind, what a free tier can reach: reCAPTCHA v3 and AWS WAF have **no puzzle
to look at** — they are a risk score and a proof-of-work, so no amount of vision
helps. FunCaptcha/Arkose's rotating 3D objects are beyond a small local model.
GeeTest and DataDome sliders are gap-alignment puzzles that classic
template-matching CV solves accurately with no model at all; that is the best
remaining free-tier win and it is **not built**.

## [2.1.0] - 2026-08-09

### Added

- **`scrapper-tool doctor`** — preflights every cascade tier and reports which
  are functional, with the exact command that fixes each one that isn't.
  `/ready` answers "can this server serve requests"; doctor answers "which tiers
  work on this machine", and it runs without the REST server (or the `[http]`
  extra) being involved at all. Tier rows are keyed by `recipe.policy.TIER_ORDER`
  so the names match `pattern_used` and `escalation_log` exactly. Exit `0` ready
  / `1` degraded / `2` not ready; `--json` for machine-readable output;
  `--require-tier <name>` turns it into a CI or container healthcheck gate.

  Two findings it surfaces that nothing else did: a browser *module* that
  imports while its *binary* is absent (the `camoufox fetch || true` in the
  Dockerfile means a build-time blip ships exactly that image), and that **E2
  cannot run on the default configuration** — the default backend is `camoufox`,
  Firefox has no CDP, and `agent_browse` hard-raises without a CDP endpoint, so
  a stock install could never reach E2 and nothing said so until a request
  escalated that far.

- **Cookies won by one tier are reused by later tiers.** A `cf_clearance`
  bought with an expensive render was computed, returned on
  `RenderResult.cookies`, and then discarded by both consumers — so every later
  tier re-fought the same wall. It is now folded into a request-scoped jar and
  carried forward, and the response reports `cookies_harvested_from`.

  Harvesting happens **before** the accept/reject branch, not after. A render
  can win a clearance and still produce no accepted signal, and that is exactly
  the case where the next tier should inherit it rather than start over.

  Scope is one request. These are deliberately never written to the recipe
  store: it lives at a fixed world-readable temp path, it is keyed by *domain*
  while cookies are per-*identity* (two callers scraping one domain as different
  users would silently share a session), its TTL is 14 days against a
  ~30-minute clearance, and its contract of "every read failure is silent" is
  right for a CSS selector and wrong for a credential, where the worst case of a
  *successful* read is impersonating the wrong user. `persist_browser_profile_dir`
  remains the sanctioned way to persist a session across requests.

- **Caller-supplied cookies are threaded through the cascade.** `scrape(url,
  cookies=...)` and the `cookies` field on `POST /scrape` carry an
  authenticated session into the tiers that can hold one. Every response that
  supplied cookies reports `cookies_applied` (tiers that carried them) and
  `cookies_skipped` (tiers that ran without them, with a reason) — without
  that, "I passed cookies and still got the logged-out page" is unfalsifiable.

  Each tier carries a session by a different mechanism, and the differences are
  the whole substance of this feature:

  - **A/B/C and replay's HTTP leg set the curl_cffi cookie jar, not a `Cookie:`
    header.** That session runs with `allow_redirects=True`, and a static header
    is re-sent verbatim across a cross-domain redirect — handing the user's
    session to whatever third-party host the redirect points at. The jar makes
    libcurl apply domain and path scoping on every hop.
  - **D passes them to Scrapling's `StealthyFetcher`, inside a guard.**
    `StealthyFetcher.__init__` is declared `(*args, **kwargs)` and `async_fetch`
    is `(url, **kwargs)`, so no signature probe can tell whether a given build
    accepts `cookies`. A rejection is caught, reported as
    `scrapling_rejected_cookies_kwarg`, and the fetch retried without them: a
    logged-out page beats a failed tier, provided the caller can see why it
    looks anonymous.
  - **E1 passes them on Crawl4AI's `BrowserConfig`**, which is the right seam
    because Crawl4AI launches its own browser. Gated on the parameter actually
    existing — Crawl4AI raises on unexpected kwargs rather than ignoring them.
  - **E2 sets them on the live browser context before browser-use attaches**,
    and deliberately *not* via `storage_state`. That is a launch argument, and
    by that point the browser and its context already exist: our stealth backend
    launched them and browser-use attaches over CDP to that same instance. A
    `storage_state` would at best seed a fresh context that nothing then drives.
    On the default `camoufox` backend E2 cannot carry a session at all, because
    Firefox has no CDP — reported as `camoufox_exposes_no_cdp_endpoint` rather
    than left to look like a working path.
  - **The render tier injects before the first navigation**, not after. The
    request that decides logged-in vs logged-out is the one `goto()` issues.
    Injection is also allowed to raise, because `_do_render_step` catches and
    logs tier exceptions properly while the page-hook path swallows them, which
    would make a failed injection invisible.
  - **`ProxyPool.assert_safe_for_credentials()` finally has a call site.** It
    was written to guard exactly this and had none. Credentialed traffic over a
    free/public proxy pool is now refused before a byte leaves the process;
    anonymous scraping over the same pool is unaffected.

- **`POST /scrape` returns 403 for cookies on an unauthenticated sidecar.**
  `SCRAPPER_TOOL_HTTP_API_KEY` is unset by default, which means `/scrape` is
  open — defensible for anonymous scraping, indefensible once a request body
  carries a live session cookie, since anyone who can reach the port could
  replay that session through this host's egress IP. Requests without cookies
  are unaffected; `SCRAPPER_TOOL_HTTP_ALLOW_UNAUTH_COOKIES=1` is the
  localhost-development escape hatch.

- **`scrapper-tool cookies export`** — domain-scoped browser-cookie extraction,
  so a logged-in page becomes scrapable. You log in normally in your own
  browser; this reads the resulting cookie for one domain and nothing else. No
  automation drives a login form and no password is ever seen. Values are never
  printed without `--print-values --yes`, jars are written `0600` inside a
  `0700` directory via an exclusive create (never created-then-chmod'd, never
  widening an existing file), and `seed-profile` writes a Playwright
  `storage_state.json` for the Docker path where cookie values never cross the
  HTTP boundary. Exit `0` found / `1` none matched / `2` usage / `3` no backend.

  New `[cookies]` extra (rookiepy, MIT). `browser_cookie3` is **LGPL** and is
  deliberately never declared — it is used only if already present in the
  environment, and a regression test asserts it appears in no dependency list
  and no lockfile.

  **Not exposed over MCP, deliberately.** An agent that can silently dump a
  user's browser cookie store is the capability not to build, and a consent
  prompt is meaningless when the caller is a model. `SKILL.md` documents the
  asymmetry so agents don't shell out to the CLI to route around it.

  Python support: rookiepy publishes version-specific wheels up to `cp312`
  (not abi3) plus an sdist, so 3.13/3.14 need a Rust toolchain to build it.
  That is why `cookies` is **not** in the CI matrix — the unit tests inject a
  fake backend instead, so coverage never depends on the extra installing.

- The `scrapper-tool` CLI now dispatches subcommands from a new
  `scrapper_tool.cli` module, where each subcommand owns its own
  `add_subparser` / `run_cli` pair. `canary.main` remains as a forwarding shim,
  so editable installs and the documented entry point keep working.

### Changed

- **Capability probes now live in one stdlib-only module,
  `scrapper_tool._extras`.** The "is this extra installed / is the browser binary
  actually on disk / is the LLM reachable" probes were defined inside
  `http_server.py`, which means they only loaded when the `[http]` extra was
  present, and `mcp.py` carried a hand-copied reimplementation of one of them
  purely to avoid importing FastAPI. `_extras` imports nothing heavier than the
  standard library at module level (every optional dependency is imported inside
  the function that needs it), so the same probes are now available to any
  caller, including a bare `pip install scrapper-tool`. `http_server` keeps its
  private probe names as thin delegators rather than aliases, deliberately: the
  sidecar's internal callers resolve them through the module namespace, so
  monkeypatching one name still steers every use of it. No behaviour change.

### Fixed

- **Wildcard CORS no longer grants credentials (security).** The sidecar
  configured `allow_origins=["*"]` together with `allow_credentials=True`. That
  pairing is forbidden by the CORS spec, and the assumption had been that it was
  inert because browsers reject it. Checked against the pinned Starlette
  (1.3.1), it is not inert: with a wildcard origin list Starlette **reflects the
  request's `Origin` header verbatim** and still sends
  `access-control-allow-credentials: true`. Any page on any origin could
  therefore make credentialed cross-origin requests to the sidecar and read the
  responses — which for a service holding an API key, and now session cookies,
  is an exfiltration path rather than a lint finding. Wildcard origins now
  disable credentialed CORS and log a warning naming the remedy. Nothing
  legitimate is lost: the spec requires enumerating origins for credentialed
  CORS anyway, and anonymous cross-origin requests still work.

- **`user_data_dir_supported` was a false negative on every current install.**
  The probe imported `browser_use.BrowserConfig` and returned False when that
  raised. browser-use 0.13 — the version this project pins — removed that class
  in favour of `BrowserProfile` / `BrowserSession`, both of which accept
  `user_data_dir` perfectly well. So `/ready` emitted
  `user_data_dir_unsupported` on correctly installed systems, advising operators
  to upgrade libraries that were already new enough, and implying Pattern D's
  Cloudflare clearance would not carry forward when in fact it would. The probe
  now walks a list of candidate config classes, which also stops the next
  upstream rename from silently reproducing the bug. Found by running the new
  `doctor` command against this repo's own environment.

- **The render tier failed on its own default path.** Whenever a profile dir was in
  play, the Camoufox backend set `persistent_context=True`, which makes Camoufox
  call `launch_persistent_context()` and return a Playwright **BrowserContext**
  rather than a Browser (its `__aenter__` is annotated
  `Union[Browser, BrowserContext]`). `render_html` then ran
  `browser.contexts[0] if ... else await browser.new_context()` against it — and a
  context has neither attribute — so every such render raised `AttributeError`.
  The cascade allocates an ephemeral profile dir on *every* `mode="auto"` run once
  `[hostile]` is installed (`_resolve_profile_dir`), and `[hostile]` ships in the
  recommended `[full]` install while `camoufox` is the default backend. So the
  documented default configuration hit this on every scrape: `_do_render_step`
  caught the error, logged `scrape.render.failed`, and the cascade escalated
  straight past the render tier to the expensive LLM tiers. Earlier live
  validation missed it because those runs drove `render_html` directly, without
  the cascade-supplied profile dir. Fixed by a new
  `agent.backends.browser.resolve_context()` that normalizes Browser-or-Context,
  prefers an already-open context, and only creates one when none exists —
  preferring the existing context also avoids attaching to a fresh *incognito*
  context on CDP-connected backends such as Obscura.

- **`cookies export --format netscape|header` no longer corrupts the default
  jar.** Every format with no `--out` wrote to `<domain>.json` — the exact path
  `load_cookies()` reads — so a Netscape export left the jar unparseable and the
  next `load_cookies(domain)` died on a raw `JSONDecodeError`. Non-JSON formats
  now get their own filenames (`<domain>.cookies.txt`,
  `<domain>.cookie-header.txt`), and `load_cookies` reports a malformed jar by
  name and shape instead of surfacing the decoder's error.

- **`doctor` can exit `0` on a correct default install.** E2 on Camoufox is
  `blocked` — Firefox has no CDP for browser-use to attach to — and that counted
  as a fault, so a healthy stock machine reported `degraded` and exited `1`
  forever, defeating the container-healthcheck use the command documents.
  Configuration-blocked tiers no longer count against overall health;
  `--require-tier e2` still fails, which is how you assert you need it.

- **A declined or non-confirmable export exits `2`, not `0`.** Declining the
  prompt, or piping without `--yes`, wrote nothing and reported success — so a
  script that checked the exit code and then read the jar believed an export had
  happened.

- **`cookies export` keeps looking past an empty browser profile.** A readable
  profile with no cookies for the domain counted as a successful read and ended
  the search. Firefox leads the order deliberately, so a user logged in on
  Chrome got "no cookies found" from an empty Firefox profile. The message now
  names the browsers actually searched and points at `--browser`.

- **`cookies export` no longer collects subdomain cookies for a parent domain.**
  The filter matched both directions, so `--domain example.com` also exported
  cookies scoped to `sub.example.com` — credentials `example.com` will never
  receive. The reverse (a parent cookie for a subdomain export) is genuine and
  still works.

- **The Netscape export no longer widens every cookie to its subdomains.** Field
  1 of that format is the include-subdomains flag and was hardcoded `TRUE`, so a
  host-only cookie handed to curl was also sent to sibling subdomains.

- **`doctor` output is ASCII.** The report header contained an em dash, which
  the Windows console renders as a replacement character — visible mojibake in
  the first line of a diagnostic that exists to be read on broken machines.

- **The `[cookies]` install hint says what it costs.** rookiepy publishes wheels
  for CPython 3.12 only, so on 3.13/3.14 the suggested command builds a Rust
  extension from source. This project pins 3.13.

- **`SCRAPPER_TOOL_HTTP_ALLOW_UNAUTH_COOKIES` is documented** in `.env.example`
  and `docs/SETTINGS.md`. It disables the 403 that refuses cookies on an
  unauthenticated sidecar, and it appeared in neither.

- **The test suite and `mypy --strict` pass on Windows.** Six cookie tests
  asserted POSIX mode bits, which NTFS reports as `0o666` regardless of how a
  file was opened; one patched `$HOME`, which Windows `expanduser` ignores in
  favour of `USERPROFILE`, so it asserted nothing; and `_harden_dir` branched on
  `sys.platform`, which mypy narrows to the checking host and then declares the
  rest of the function unreachable. Linux CI saw none of it.

## [2.0.0] - 2026-07-24

The autonomous-cascade release. One `scrape()` call now runs a self-driving
ladder — replay → HTTP → Pattern D → stealth render → LLM — that escalates only as
far as each site forces it, learns a cheap CSS recipe from every expensive win,
and remembers per-domain which tier works. Adds site-level `map`/`crawl`, proxy
rotation, an Agent Skill for LLM clients, and observability for all of it; ports
to browser-use 0.13; and sweeps the dependency tree (with six transitive CVEs
fixed via overrides).

**Breaking:** E2 (the interactive browser-use agent) no longer runs
automatically — pass `interactive=true` for login/pagination/form flows; and
E2-on-Camoufox now raises rather than silently downgrading, because browser-use
0.13 attaches over CDP and Camoufox (Firefox) has none. Both are detailed below
with migration notes. The major bump reflects these cascade-behaviour changes;
the low-level pattern/extractor API is unchanged.

### Changed (dependencies)
- **browser-use 0.5.9 → 0.13.6 (BREAKING for E2).** 0.13 dropped the
  `browser_context=` / `page=` handoff our stealth fix used and attaches over CDP
  only — while *silently ignoring* the old kwargs rather than raising, so an
  un-ported upgrade would have run E2 on an unpatched Chromium with no stealth
  and no error. E2 now attaches via `BrowserSession(cdp_url=…, keep_alive=True)`.
  Patchright launches with a debug port and Obscura passes its own CDP endpoint;
  Camoufox has no CDP (it's Firefox → WebDriver BiDi), so E2 on Camoufox now
  raises `ConfigurationError` naming the fix rather than silently downgrading.
  Camoufox stays the default for the render tier and E1. Contract tests assert
  the *real* installed browser-use API, since every mocked test passed against
  the removed one.
- **TLS impersonation ladder refreshed** to `chrome146 / chrome142 / safari260 /
  firefox147 / chrome133a` (was `chrome133a / chrome124 / safari18_0 /
  firefox135`) for curl_cffi 0.15, and the single-shot path to `chrome146`. A
  stale ladder is itself a fingerprint — impersonating a Chrome build no real
  user runs is as identifying as a bot UA. Two drift guards added: every rung is
  checked against curl_cffi's own target list, and the lead profile against the
  newest Chrome it ships.
- **Stopped resolving pre-releases.** `prerelease = "allow"` (left over from when
  Crawl4AI was pre-release only) was dragging the tree onto alphas — lxml 7.0a3,
  pydantic 2.14a1, curl-cffi 0.16b1, mcp 2.0b2. Removed.
- **Upgraded** mypy 1.20→2.3, fastapi 0.135→0.139, uvicorn 0.46→0.51, crawl4ai
  0.9.0→0.9.2, selectolax 0.4.7→0.4.11, lxml 6.1.0→6.1.1, pillow 12.2→12.3, mcp
  1.27→1.28, pytest 9.0→9.1, ruff 0.15.12→0.15.22. In the `[full]` environment
  browser-use's exact pins hold pydantic at 2.12.5 and scrapling at 0.4.6
  (accepted, not overridden — they guard browser-use's LLM-tool-call and CDP
  paths); a `[hostile]`-only install still gets scrapling 0.4.11. browser-use's
  exact `typing-extensions==4.15.0` pin *is* overridden (→≥4.16), as it's
  additive and only dragged other packages back.

### Added
- **Agent Skill for driving scrapper-tool from an LLM.**
  `skills/scrapper-tool/SKILL.md` is a portable, self-contained instruction file
  (Agent Skills format) that teaches Claude, Cursor, or any agent which
  entrypoint to call, how the auto-escalating cascade works, how to ask for
  structured data, and how to read the result. Install instructions per tool in
  `skills/README.md`. Also fixed a consistency slip the F1 work introduced:
  `crawl_site()` (library) now defaults `respect_robots=True`, matching REST/MCP.
- **One library entrypoint: `scrapper_tool.scrape` and `crawl_site`.** The whole
  autonomous cascade — replay → HTTP ladder → Pattern D → render → E1 → (E2 if
  `interactive`), with recipe learning, per-domain tier memory, challenge
  detection, and proxy rotation — is now one `await scrape(url, schema=...)` call
  with no REST sidecar or MCP server to stand up. It delegates to the same
  cascade the `/scrape` endpoint runs (not a parallel implementation), so the
  three surfaces can't drift; the cascade body's FastAPI imports are lazy, so the
  library call needs no `[http]` extra. `crawl_site` streams `CrawlPage`s,
  running that cascade per page.
- **Observability for the intelligence tiers.** `/metrics` gains
  `scrapper_challenge_detected_total` (by bot vendor),
  `scrapper_recipe_events_total` (hit / learned / drift), and
  `scrapper_policy_skips_total` (by the tier per-domain memory started at) — so
  the payoff of challenge detection, learn-once/replay, and the self-tuning
  cascade is visible on a dashboard rather than inferred from latency. Derived
  from the escalation log the cascade already produces, so no call site is
  re-instrumented.
- **Per-domain tier memory — the self-tuning cascade.** `/scrape` and MCP
  `auto_scrape` now remember which tier reached content on each domain and start
  there next time, skipping the tiers a domain has repeatedly proven it doesn't
  need (e.g. an Akamai/Cloudflare site where the ladder always 403s and only a
  render works). On by default (`SCRAPPER_TOOL_DOMAIN_POLICY=0` disables), stored
  under `<recipe dir>/policy/`. Deliberately conservative: it only skips *cheaper*
  tiers (never jumps past a working one, so it can never produce a wrong answer,
  only a faster one), requires two wins at the same tier before trusting a domain,
  expires after 24h so a site that tightened *or relaxed* is re-discovered, and
  only a real win teaches it — a blocked result never does. The replay tier still
  runs first regardless.
- **E1 renders through the Obscura CDP server when `browser="obscura"`.** Until
  now that setting only validated the name — E1 still launched Crawl4AI's own
  Chromium and the Obscura server was never touched. E1 now sets
  `BrowserConfig(cdp_url=…, use_managed_browser=True)` (crawl4ai ignores `cdp_url`
  without the managed flag) and drops the persistent profile, which is mutually
  exclusive with a CDP attach. A contract test asserts the real crawl4ai
  `BrowserConfig` still accepts these kwargs, so an upgrade that renames them
  fails loudly instead of silently reverting to a local browser.
- **`obscura_fetch` — dependency-light single-URL render** via
  `obscura fetch --dump {html,text,links,markdown,…}`. No Playwright, no Camoufox
  binary; `dump="markdown"` uses Obscura's built-in DOM→markdown as an E1-lite
  for LLM-ready text. Single-page, so a non-zero exit raises rather than
  returning an empty string an extractor would silently accept.
- **Stealth-render cascade tier (no LLM).** `/scrape` and MCP `auto_scrape` now
  try a stealth-browser render plus the existing deterministic extractors
  between Pattern D and the LLM tiers, reported as `pattern_used="render"` with
  `tokens_used=0`. On by default (`SCRAPPER_TOOL_RENDER_TIER=0` disables);
  skipped without an entry in `pattern_attempts` when `[llm-agent]` is absent.
  Measured motivation: one target returned 403 on all four TLS profiles while
  rendering 1.35 MB of genuine content, and another went from 4 extractable
  headlines to 212 once rendered — both then extractable with zero tokens, so
  the LLM is now genuinely the last resort rather than the first escalation.
  Success is judged on extracted content, not status code, so a 403 carrying a
  real rendered DOM is a win. The cascade-resolved profile directory is shared
  with the browser, carrying clearance cookies forward from earlier rungs, and
  the rendered DOM becomes `intermediate_raw_text` when the LLM tier still runs.
- **Site-level scraping: `/map` + `/crawl` (REST), `map_site` + `crawl_site`
  (MCP).** `map` discovers URLs from sitemaps (via robots.txt `Sitemap:`
  directives, falling back to `/sitemap.xml`) plus links on the seed page —
  no browser, no LLM. `crawl` walks a site breadth-first running the **full auto
  cascade per page**, so every page inherits recipe replay, the render tier,
  challenge detection, and proxy rotation, and the recipe learned on page one
  makes the rest of the crawl cheap. Bounded by depth / max_pages / concurrency,
  with `hit_page_limit`, `hit_depth_limit`, and `queued_but_unvisited` reported so
  a bounded crawl is never mistaken for a complete one. Page HTML is omitted
  unless requested (a 50-page crawl of rendered pages is tens of MB of JSON).
- **`respect_robots` is now actually enforced.** The setting has existed since
  v1.0 and defaulted to True, but nothing read it beyond a startup log line. The
  crawler honours robots.txt by default, including `Crawl-delay` — fractional
  values included, which Python's own `RobotFileParser` silently discards because
  it parses that directive with `int()`. Status handling follows RFC 9309: 4xx
  (including the 403 anti-bot systems often serve for robots.txt) means no rules
  published; 5xx or unreachable is a full disallow. Fetched once per origin per
  hour. A hostile `Crawl-delay` is capped at 10s of real waiting.
- **Learn-once / replay (`pattern_used="replay"`).** When an expensive tier
  succeeds, the cascade derives the CSS selectors that would have produced the
  same data for free, verifies them against that page, and caches the recipe per
  domain. The next request for that domain replays it — a fetch plus a
  selectolax parse instead of a browser launch or an LLM call. On by default
  (`SCRAPPER_TOOL_RECIPE_CACHE=0` disables; `SCRAPPER_TOOL_RECIPE_DIR` relocates
  the cache). Wired into both REST `/scrape` and MCP `auto_scrape`.
  - Recipes carry the tier they were learned from, so a render-learned recipe is
    replayed with a render rather than silently returning nothing over a raw
    fetch — and when its selectors provably also match the body A/B/C already
    fetched, it is downgraded to a fetch recipe so future replays skip the
    browser entirely.
  - Drift self-heals: a recipe that stops matching is evicted and the normal
    cascade re-derives a fresh one.
  - No recipe is derived for JSON-LD/microdata wins (Pattern B already handles
    those deterministically) or for pages whose only handles are build-generated
    class hashes. Refusing costs one full-price request; a wrong recipe would
    cost correctness.
- **Challenge detection now steers escalation, and is reported.** Every
  `/scrape` and `auto_scrape` response carries `challenge_detected` — the bot
  vendor that walled us (`cloudflare`, `radware`, `datadome`, `perimeterx`,
  `akamai`, `kasada`, `incapsula`, `unknown`) or null. Previously the
  heuristics were private to `http_server`, Cloudflare-only, and used solely to
  pick a Scrapling retry strategy; MCP had none at all. On a non-Cloudflare
  wall the cascade now skips Pattern D and goes straight to the render tier,
  because Scrapling's only anti-bot weapon (`solve_cloudflare`) doesn't apply
  and D would spend a browser launch re-fetching the same interstitial. A
  Cloudflare wall still runs D — that is what it is for.
- **Obscura browser backend (experimental).** `browser="obscura"` connects to
  an external Obscura CDP server (`obscura serve`) via Playwright
  `connect_over_cdp`, returning a real Playwright browser that drives E2
  (`agent_browse`) directly. Lightweight (~30 MB RAM) alternative to Camoufox.
  Configured via `SCRAPPER_TOOL_AGENT_OBSCURA_CDP_URL` (default
  `ws://127.0.0.1:9222`). Non-default and benchmark-gated — measure its real
  detection rate via the `canary` CLI before trusting it on protected sites. A
  profile-gated `obscura` service is included in `docker-compose.yml`.

### Fixed
- **European decimal commas no longer multiply prices by 100.** Pattern C stripped
  every comma before parsing, so `"19,99"` became `Decimal("1999")` — silent, with
  no error and a plausible-looking number. Pattern B had the mirror-image bug:
  it handed the raw string to `Decimal()`, so the US `"1,299.99"` raised and the
  price came back as `None`. Both now use one shared parser
  (`scrapper_tool._money.parse_price`) that infers the separator from the
  string's shape: with both present the last one is the decimal (`1,299.99` and
  `1.299,99` both give 1299.99); a lone comma with 1-2 trailing digits is a
  decimal, three is a thousands group. Space/NBSP/apostrophe grouping is handled,
  and `decimal_sep="."`/`","` forces an interpretation when the locale is known.
  The one irreducibly ambiguous case — a lone dot with three digits, `"1.299"` —
  keeps the US reading, and is documented rather than guessed.
- **A bad per-call backend name returns 503, not 500.** The browser, LLM,
  fingerprint, behavior, and captcha resolvers raised bare `ValueError` on an
  unknown name, which surfaced as an unhandled 500. They now raise
  `ConfigurationError`, which the REST layer already maps to 503 — a
  misconfiguration the caller can fix, not a server fault.
- **The anti-bot block heuristic is no longer duplicated.** E1 and E2 carried
  byte-identical copies of a substring list, so teaching one about a new vendor
  left the other behind. Both now call
  `scrapper_tool._challenge.looks_like_block_message`, which reuses the same
  per-vendor signature table the cascade uses (a navigation error often carries
  the wall's own hostname) and adds the generic 429 / rate-limit wording that
  neither copy had.

### Added (batch)
- **`batch_fetch` via the `obscura` CLI** (`scrapper_tool.crawl.batch`) — renders
  many URLs in one process via `obscura scrape --concurrency`. A fast path for
  bulk retrieval of pages already known to be unprotected; it gives up the TLS
  ladder, recipe replay, challenge detection, proxy rotation, and per-page
  escalation, so `crawl()` remains the right call for anything else. Output is
  parsed tolerantly (array, single object, or JSON Lines; alternative field
  names) and a non-zero exit still returns the records that did parse, with
  unparsed and never-returned URLs both reported rather than dropped.

- **A CSS-shaped `schema_json` now wins at tier 1.** The A/B/C tier ran only the
  JSON-LD and microdata extractors, so a caller supplying a CSS schema always fell
  through to Pattern D and paid for Scrapling's browser at minimum — even on a
  plain server-rendered listing whose raw markup had everything the selectors
  needed. Tier 1 now runs the same extractor pipeline as the tiers below it, and
  its response carries the extracted rows in `data`.

### Changed
- **BREAKING (cascade behaviour): E2 no longer runs automatically.** A blocked
  E1 used to auto-escalate into the browser-use agent loop on every `mode=auto`
  scrape. E2 is the most expensive tier by a wide margin and the only thing it
  can do that the render tier can't is *interact* — a page that is simply walled
  will wall the agent too, just slower and for many more tokens. Pass
  `interactive: true` (REST `/scrape`) or `interactive=True` (MCP
  `auto_scrape`) for targets that genuinely need login / pagination / dynamic
  forms. Otherwise the cascade stops at E1 and returns E1's blocked result,
  which carries the escalation log and any partial content. An explicit REST
  `mode="browse"` is a direct request for E2 and is never gated. To restore the
  old behaviour, set `interactive: true` on the calls that relied on it.
- **Captcha solver cascade is now actually wired into Pattern E.** Previously
  `get_captcha_solver(config)` was constructed and discarded (`_ =`) in both E1
  and E2, so `.solve()` never ran — only Camoufox's built-in `humanize` defeated
  Turnstile. The solver now runs on the live page via a browser-use
  `on_step_end` hook (E2) and a Crawl4AI `after_goto` hook (E1), through a new
  mechanism-aware DOM helper (`captcha_dom`): stealth auto-pass first, in-context
  handling preferred for Turnstile, foreign-token injection only for
  portable-token kinds (reCAPTCHA / hCaptcha).
- **Behavior policy is now wired in** the same way (page-level settle/scroll
  shaping in E2; a minimal pre-return settle in E1). Previously discarded.
- **MCP `auto_scrape` now uses the same accept logic as REST `/scrape`.** The
  two surfaces shared a cascade in name only — MCP always escalated to an LLM
  call whenever a schema was supplied, even when Pattern B/C/D produced a valid
  signal. Both now delegate to one shared `classify_extraction_success`
  (extracted from REST's classifier; REST behavior is unchanged).

### Removed
- **Zendriver and Botasaurus browser backends** (and their `zendriver-backend` /
  `botasaurus-backend` extras). Both returned `playwright_browser=None`, so
  `agent_browse` raised `AgentError` at runtime for them — they were never
  drivable via Pattern E. The lightweight/CDP niche they aimed at is now filled
  by the Obscura backend.

## [1.4.2] - 2026-05-06

Hotfix release. v1.4.0/v1.4.1's extractor registry bootstrap had a
short-circuit bug — when one of the built-in extractor modules was
imported before the first ``get()`` call (which happens in normal
flow because ``css.py`` is imported via ``looks_like_css_schema``),
the ``if not _REGISTRY`` check skipped registering the other three
built-ins. Result: every D-step ``/scrape`` call raised
``KeyError: Unknown extractor 'json_ld_product'`` and surfaced as
``SidecarBackendDown`` to the affiliate.

### Fixed

- ``_extractors.get()`` and ``_extractors.all_names()`` now bootstrap
  unconditionally. Python's module cache makes the imports a near-no-op
  on the second+ call, so the previous early-return was an over-zealous
  optimization that lost correctness.

## [1.4.1] - 2026-05-06

Hotfix release. v1.4.0's ``solve_cloudflare="auto"`` default did a
probe-first prelude even for ``mode="hostile"`` callers — recon-pinned
hostile vendors (Amayama, Megazip, Tasca) wasted ~3s on the prelude
probe and risked Scrapling's internal CF-retry loop firing twice
(observed pushing per-call latency past the 200s sidecar timeout).

### Fixed

- When ``mode="hostile"`` is set, ``solve_cloudflare="auto"`` now
  resolves to ``True`` (skip the probe; solve straight away). This
  preserves the v1.3.0 cost story for hostile-pinned adapters while
  keeping the probe-first auto behavior for ``mode="auto"`` callers.
- Live smoke against PartsPilot's Amayama probe set: pre-1.4.1 the
  cascade timed out at 200s with `SidecarBackendDown`; post-1.4.1
  back to ~17s + structured Product (matches v1.3.0 baseline).

## [1.4.0] - 2026-05-06

SPA-vendor unblock + observability + the simple-by-default API. Closes the
gap between "Pattern D defeats Cloudflare" and "extraction returns rows"
for vendors whose result pages render in HTML cards rather than
schema.org/Product LD+JSON. Adds smart defaults so most callers stop
needing per-vendor flag combos. Adds `escalation_log` + `/metrics` for
debugging + ops. Backward-compatible — every flag from v1.3.0 keeps
working.

The deliberate split this release introduces:

- **Simple path** (95% of callers): `POST /scrape {"url": "..."}` or
  `{"url": "...", "schema_json": {...}}`. Sidecar picks the right pattern.
- **Controllable path** (adapters with vendor recon): explicit `mode`,
  `solve_cloudflare`, `pattern_d_network_idle`, `persist_browser_profile_dir`
  fields work as before.

### Added

- **CSS-schema extraction inside Pattern D**. When `schema_json` is
  shaped like `{"baseSelector": "...", "fields": [...]}`, Pattern D
  applies it directly to the HTML it just fetched — no LLM call, no
  E1 escalation. Built on selectolax (a core dep), works regardless
  of which extras are installed. Detected via the new
  `_extractors.css.looks_like_css_schema` helper. Pydantic-shaped
  schemas continue to route through E1's LLM path unchanged.
- **`intermediate_raw_text`** on every `/scrape` and `auto_scrape`
  response. Always populated when Pattern D ran, regardless of whether
  the cascade returned at D or escalated. Lets adapters recover D's
  HTML for custom in-process parsers (Megazip's selectolax fallback)
  without depending on the sidecar's success classifier.
- **`escalation_log: list[dict]`** on responses. Each entry carries
  `{step, outcome, reason, duration_s, detail}`. Replaces the opaque
  `pattern_attempts: list[str]` for ops debugging — operators can now
  see WHY a cascade escalated, not just WHICH steps ran. Outcomes:
  `won | failed | rejected | skipped`. Reasons: `ok | blocked |
  no_signal | extra_missing | exception`. The legacy `pattern_attempts`
  field stays alongside (derived).
- **Smart defaults — auto-CF detection** (`solve_cloudflare="auto"`
  default). Pattern D's first fetch goes WITHOUT the solver. If the
  response body matches a CF challenge fingerprint
  (`<title>Just a moment...</title>` / `cf-mitigated"` / status 403/503
  with CF body), redo with the solver. Saves ~10s per call on vendors
  that don't gate behind CF. Disable with explicit `solve_cloudflare:
  true` or `false`.
- **Smart defaults — auto-SPA detection**. After Pattern D returns no
  signal, if the HTML looks like an unhydrated SPA shell (small + has
  `id="root"`, `data-reactroot`, `window.__NUXT__`, etc.), retry once
  with `network_idle=true`. Saves operators from having to know which
  vendors need the SPA-hydration wait.
- **New `_extractors/` module** — extractor registry with built-ins:
  `json_ld_product` (lifted from existing B/C), `microdata_price`
  (lifted from existing C), `css` (NEW; selectolax), `open_graph`
  (NEW; OpenGraph product tags). All exposed via
  `scrapper_tool._extractors.get(name).extract(html)`.
- **`solve_cloudflare`** field on `ScrapeRequest`. Accepts
  `"auto"` (default), `True`, or `False`.
- **`/metrics` endpoint** — Prometheus exposition.
  `scrapper_pattern_used_total`, `scrapper_responses_structured_total`,
  `scrapper_responses_unstructured_total`,
  `scrapper_pattern_duration_seconds` (histogram per step+outcome),
  `scrapper_cascade_steps`, `scrapper_user_data_dir_reused_total`.
  Returns 503 when `prometheus-client` isn't installed (older `[http]`
  installs); the bundled Docker image always has it. Adds
  `prometheus-client>=0.20` to the `[http]` extra.

### Changed

- **Pattern D's default behavior changed**: `solve_cloudflare` is now
  `"auto"` (was implicit `True` in v1.3.0). Most callers see lower
  cold-call latency for non-CF vendors; CF-protected vendors still
  get the solver via auto-detection. To restore strict v1.3.0 behavior,
  set `solve_cloudflare: true` explicitly.

### Documentation

- **New `docs/cookbook.md`** with worked recipes per vendor shape:
  server-rendered LD+JSON (Amayama), SPA with CSS cards (Tasca),
  D-then-custom-parser hybrid (Megazip), LLM extraction with strict
  schema, pure D no-escalation, cross-request CF clearance reuse,
  force-pattern shortcuts. Plus debugging recipes (`escalation_log`
  walkthrough, `/ready` capability check, `/metrics` query).
- `docs/http-sidecar.md` — new "Two paths: simple by default,
  controllable when you need it" section near the top. Smart-defaults
  table. Response-anatomy breakdown. `/metrics` documentation.

### Migration notes

- All additions are additive. No callers break.
- Adapters serving SPA vendors should pass a CSS-shaped `schema_json`.
  See `docs/cookbook.md` Recipe 2 (Tasca) and Recipe 3 (Megazip).
- Adapters that pin `solve_cloudflare: true` keep working but waste
  ~10s on non-CF probes. Drop the flag to opt into auto-detection.
- The legacy `pattern_attempts` is still emitted; switch consumers to
  `escalation_log` opportunistically. Targeted for v2.0.0 removal.

## [1.3.0] - 2026-05-06

Tasca-cost release. Pattern D's Cloudflare clearance now carries forward to
E1/E2 within a cascade invocation via a shared per-request browser profile,
eliminating the redundant CF challenges that pre-1.3.0 caused E-tier
escalations to fresh-fight already-bypassed sites.

### Estimated impact (Tasca shape — D fetches but extraction needs LLM)

- **Pre-v1.3.0**: D solves CF (6-15s), discards. E1 fresh-fights CF (LLM call
  wasted, ~30s, often fails). E2 fresh-fights CF (LLM call wasted, ~30s).
  Total ~70s, 2 LLM calls, no result.
- **Post-v1.3.0**: D solves CF (6-15s), captures hydrated HTML. If still no
  signal → E1 inherits the cleared profile, navigates straight to result
  rows, LLM extracts in 5-10s. Total ~25s, 1 LLM call, result returned.

Net: **~64% latency cut, 50% LLM cost cut, plus failure → success conversion**
for the entire class of "D defeats CF but the page schema needs an LLM."

### Added

- **Per-cascade ephemeral browser profile** (default behavior). When
  `mode=auto` or `mode=hostile` runs against a request that might invoke
  Pattern D, the sidecar creates a `tempfile.mkdtemp("scrapper-cascade-")`
  and threads it as `user_data_dir` to D, E1, and E2. Cookies (including
  `cf_clearance`) persist on disk between launches, so once D solves CF,
  E1/E2 inherit the cleared session. Dir is cleaned up on every exit path
  (success, blocked, exception).
- **`persist_browser_profile_dir: str | None = None`** on `ScrapeRequest`.
  Caller-provided absolute path that overrides the ephemeral default. Use
  for poll-style workloads that hit the same domain repeatedly. Caller
  owns lifecycle: per-vendor isolation, ~30 min TTL rotation to dodge
  Cloudflare's stale-profile detection. The sidecar NEVER deletes a
  caller-provided dir.
- **`AgentConfig.user_data_dir`** field. Threaded through to
  `crawl4ai.BrowserConfig` (with `use_persistent_context=True`) and
  `browser_use.BrowserConfig` when set. Env var
  `SCRAPPER_TOOL_AGENT_USER_DATA_DIR` for direct callers of
  `agent_extract` / `agent_browse` who want cross-call persistence
  outside the cascade.
- **`/ready.checks.user_data_dir_supported`** capability probe + warning.
  Inspects the installed Crawl4AI / browser-use `BrowserConfig`
  signatures (no browser launch — pure introspection). When either lib
  is missing the kwarg (older releases), the warning surfaces so
  operators know D's CF clearance won't carry forward to E1/E2.
- **`hostile_only` + `hostile_fallback` + `pattern_d_network_idle` +
  `persist_browser_profile_dir`** on the MCP `auto_scrape` tool. Mirrors
  the REST request fields. The MCP tool also manages its own profile-dir
  lifecycle (mkdtemp on entry, rmtree in finally).

### Internal refactors

- Extracted `_resolve_profile_dir` helper. Encapsulates the (mode, extra,
  caller-dir) decision matrix that picks ephemeral vs persistent vs none.
- Extracted `_do_scrape_inner` / `_auto_scrape_inner` from the wrapping
  try/finally. No behavior change; just keeps the cascade body legible.

### Migration notes

- Default behavior change: `mode=auto` and `mode=hostile` now create a
  temp dir on every invocation that might invoke D (when `[hostile]` is
  installed). Disk I/O overhead: ~1-3 MB per request, ~1-3s of mkdtemp
  + cleanup. On high-throughput sidecars (>10 req/s), monitor inode
  pressure. Cleanup is in `try/finally` so dirs don't accumulate on
  failure paths.
- Operators wanting the pre-v1.3.0 behavior (no shared dir) can keep
  `[hostile]` uninstalled — the cascade then falls through to E1
  directly, just like v1.1.x.
- Adapters wanting cross-request reuse: set
  `persist_browser_profile_dir=/var/lib/scrapper/profiles/<vendor>/`.
  Per-vendor isolation + ~30 min rotation are caller responsibilities.
- If `/ready.checks.user_data_dir_supported=false`, your installed
  Crawl4AI / browser-use versions silently ignore `user_data_dir`. The
  cascade still works, but D's CF clearance doesn't carry forward.
  Upgrade: `pip install -U crawl4ai>=0.6 browser-use>=0.5`.

## [1.2.0] - 2026-05-06

Tasca-unblock release. Three additive request fields and one additive response
field that let SPA-rendered hostile vendors work end-to-end and let downstream
consumers stop reimplementing the success classifier. Builds on v1.1.3's
Pattern D wiring.

### Added

- **`mode="hostile"`** on `ScrapeRequest`. Invokes Pattern D directly, skipping
  the 4-profile A/B/C ladder. Use for vendors recon-classified as hostile
  (Cloudflare Turnstile, Akamai EVA, DataDome) where A/B/C is known to fail.
  Saves ~2-3s per call by skipping the doomed profile attempts and cuts 4
  noise entries from `pattern_attempts`. Pairs with the new
  `hostile_fallback: bool = True` field — set False to surface D failures
  rather than silently paying for an LLM call (returns 422 on D-fetch
  failure, 503 when `[hostile]` extra is missing).
- **`pattern_d_network_idle: bool = False`** on `ScrapeRequest`. When True,
  Pattern D's Scrapling fetcher waits for the page's network to settle before
  returning HTML. Required for SPA-rendered hostile vendors (Tasca,
  RevolutionParts dealers behind CF) where results lazy-load via JS after CF
  clearance. Adds ~5-15s to D's fetch time; auto-bumps the per-fetch timeout
  floor to 30s when set.
- **`hostile_only: bool = False`** + **`hostile_fallback: bool = True`** +
  **`pattern_d_network_idle: bool = False`** on the MCP `auto_scrape` tool.
  Same semantics as the REST request fields.
- **`is_structured: bool`** on every `/scrape` and `auto_scrape` response.
  True when the sidecar's classifier accepted the page (A/B/C / D succeeded
  with structured signal, OR E1/E2 returned `data` without the `_raw`
  free-form-text marker). False on blocked / errored / `_raw`-only responses.
  Removes the need for downstream consumers to derive this from response
  shape; the sidecar already classifies via `_classify_extraction_success`
  (A/B/C, D) and `_is_e_tier_structured` (E1, E2). Replace local derivation
  with `payload.get("is_structured", False)`.

### Internal refactors

- Extracted `_do_scrape_e_tier` helper from `_do_scrape` to share the E1 → E2
  cascade between `mode="auto"` and `mode="hostile"` (with `hostile_fallback=True`).
  No behavior change for the existing path; the helper is a pure lift.
- Extracted `_continue_to_e_tier` helper from MCP `auto_scrape` for the same
  reason — shared between the normal cascade and the new `hostile_only=True`
  path.

### Migration notes

- All four fields are additive; no existing callers break.
- Downstream consumers reading the response can replace local `is_structured`
  derivation with `payload.get("is_structured", False)`. The three-iteration
  shape-guessing pattern (PartsPilot's `agent_client.ScrapeResult.is_structured`)
  becomes a 1-line read.
- For MCP clients that need `mode="hostile"` semantics, use
  `auto_scrape(url, hostile_only=True)`.
- For SPA-rendered hostile vendors, set `pattern_d_network_idle=True` (REST)
  or pass it to `auto_scrape` (MCP).

## [1.1.3] - 2026-05-05

Cascade-correctness fix. The `/scrape` endpoint and `auto_scrape` MCP tool documented their auto-escalation as **A/B/C → D → E1 → E2** since v1.1.0, but the implementation actually ran **A/B/C → E1 → E2** — Pattern D (Scrapling, the cheap-but-stealthy escalation for Cloudflare-Turnstile / Akamai EVA / DataDome vendors) was unreachable from either surface even when the `[hostile]` extra was installed. Reported by a downstream API consumer 2026-05-04. Result: every hostile vendor that A/B/C couldn't read paid for an LLM call (E1 / E2) that Pattern D could have served for free. The bundled Docker image (`ghcr.io/valerok/scrapper-tool:latest`) ships `[hostile]` via `[full]`, so most published-image users will see immediate cost relief on hostile vendors after upgrading.

### Fixed

- **`/scrape` (REST) and `auto_scrape` (MCP) now invoke Pattern D between A/B/C and E1.** When A/B/C raises `BlockedError` (or, with `schema_json` set, returns no structured signal), the cascade tries `scrapper_tool.patterns.d.hostile_client` — Scrapling's `StealthyFetcher` with `solve_cloudflare=True` — before paying for an LLM call. Pattern B/C extraction runs over D's HTML using the same success classifier as the A/B/C step, so D is "A/B/C with a stronger fetcher" semantically. On success, the response carries `pattern_used="d"`. Pre-1.1.3 these surfaces never invoked Pattern D regardless of `[hostile]` install state.
- Pattern D is invoked only when the `[hostile]` extra is installed (probe via `_hostile_available`). When it isn't, the D step is skipped silently — `pattern_attempts` does NOT include `"d"` — and the response carries `hostile_skipped: true` so operators can see at a glance that an LLM call was paid where Scrapling could have served the page.
- D failures (Scrapling itself blocked, network error, page returned no signal) fall through to E1 with `"d"` recorded in `pattern_attempts` for traceability.
- The v1.1.2 `force_llm_extract=true` flag still routes to the LLM as before — D inherits the same opt-out, so `force_llm_extract` callers still reach E1 even when D could have read the page. The flag's contract ("I want the LLM to apply my schema") is preserved.

### Added

- **`hostile_skipped: bool`** on every `/scrape` and `auto_scrape` response. `true` means the cascade reached the D step but `[hostile]` wasn't installed; `false` means D was either invoked (successfully or not) or never reached (e.g. A/B/C succeeded). Use this in observability to gauge `pip install scrapper-tool[hostile]` install ROI for your traffic.
- **`/ready.checks.warnings: list[str]`**. Currently emits `"hostile_not_installed: cascade will skip Pattern D and pay LLM costs on hostile vendors. Install with: pip install scrapper-tool[hostile]"` when `[hostile]` is missing. Does NOT change `status` — operators that want a hard gate can grep `warnings` themselves; the existing `ready` / `degraded` / `not_ready` boundary is preserved.
- **`pattern_used` enum gains `"d"`.** New full set: `"a_b_c" | "d" | "e1" | "e2"`. Strict additive change — callers that branch on the existing three values keep working with a new branch they can opt to handle.
- New unit-test classes covering the D path: `TestScrapeWithPatternD` (7 cases — D wins, D missing, D fails → E1, `force_llm_extract` short-circuit, `mode="fetch"` does not invoke D, `/ready` warnings emitted/suppressed) and `TestAutoScrapeWithPatternD` (D win + D-skipped-no-extra) on the MCP surface.

### Migration notes

- **Docker users**: `docker compose pull && docker compose up -d --force-recreate`. The `1.1.3` image still ships `[hostile]` via `[full]`, so the cascade gains Pattern D on the first restart with no compose changes.
- **`pip install scrapper-tool[http]` users**: install layer unchanged; you keep the lean default. To get Pattern D, add `[hostile]` (`pip install scrapper-tool[http,hostile]`) — note the `[hostile]` / `[llm-agent]` `lxml` conflict in `[tool.uv].conflicts`, install via `[full]` if you also need Pattern E.
- **Callers reading `pattern_used`**: handle `"d"` as a success case alongside `"a_b_c"`. The response shape (top-level `product`, `json_ld`, `microdata_price`, `raw_text`) matches the A/B/C path because D runs the same B/C extractors.
- **No breaking changes** to the REST or MCP request schemas. `force_llm_extract`, `mode`, `schema_json`, etc. all behave identically.

## [1.1.2] - 2026-05-03

Image hardening + behaviour-correctness release. Six gaps surfaced by a downstream consumer ([PartsPilot affiliate-service](https://github.com/ValeroK/affiliate-service) 2026-05-02 manual smoke against the published `1.1.0` image) — four packaging gaps that made Pattern E silently broken, and two behaviour gaps that wasted LLM budget. All fixed upstream so consumers no longer carry runtime-install workarounds in their compose stacks.

### Breaking changes

- **Default image `ENTRYPOINT`** flipped from `scrapper-tool-mcp` (stdio MCP) to `scrapper-tool-serve` (REST sidecar on port 5792). The README + `docs/http-sidecar.md` already treat the REST sidecar as the primary surface for non-MCP callers; the entrypoint now matches. **MCP-mode users override** with `entrypoint: ["scrapper-tool-mcp"]` in compose — see `docs/mcp.md`. The MCP entrypoint is unchanged; only the *default* moved.
- The image's `HEALTHCHECK` now probes `GET /health` over the REST sidecar (port 5792) instead of importing Python modules. This matches the new entrypoint; MCP-mode users either ignore the healthcheck or override with `--health-cmd`.

### Fixed (image — were silent breakage in v1.1.0/1.1.1)

- **Bundle Playwright Firefox by default**. The runtime stage now runs `playwright install firefox` alongside Chromium. Pattern E1 (`agent_extract` via Crawl4AI) and Pattern E2 (`agent_browse` via browser-use) need Firefox; previously the pip extras were installed but the binary was missing, so any Pattern E call against a real site 500'd with `BrowserType.launch: Executable doesn't exist at firefox-*/firefox`. `/ready` lied about this — see the `agent_runnable` fix below.
- **Add the GTK / Cairo / GDK / X11 libs Firefox needs to launch**. The runtime stage adds `libgtk-3-0`, `libpangocairo-1.0-0`, `libgdk-pixbuf-2.0-0`, `libcairo-gobject2`, and `libxcursor1`. Without these, Firefox crashes at launch with `Host system is missing dependencies to run browsers`.
- **Pin `camoufox[geoip]>=0.4`** in the `[llm-agent]` extra (was bare `camoufox>=0.4`). Camoufox v0.4+ raises `NotInstalledGeoIPExtra` on every browser launch unless `geoip2` is installed; the extra was effectively non-functional out of the box.
- **`INSTALL_CAMOUFOX` build arg now defaults to `1`** in the bundled Dockerfile. `camoufox fetch` runs at build time so the stealth Firefox profile is on disk for callers that flip `SCRAPPER_TOOL_AGENT_BROWSER=camoufox`. Override with `--build-arg INSTALL_CAMOUFOX=0` for a smaller image.

### Fixed (behaviour)

- **`/ready` reports `agent_runnable` separately from `agent_installed`** (was: only the latter). `agent_installed=true` only proves the Python `[llm-agent]` extra is importable; `agent_runnable=true` additionally proves the on-disk browser binary for the configured `SCRAPPER_TOOL_AGENT_BROWSER` is present. **Operators should gate Pattern E calls on `agent_runnable`, not `agent_installed`.** Status resolution: `ready` requires `agent_runnable && llm_reachable && llm_model_available`; otherwise `degraded` (sidecar can still serve A/B/C cheaply via `/fetch` and `/scrape mode=fetch`); `not_ready` only when the extra itself is missing.
- **`/scrape mode=auto` no longer always escalates to E1 when `schema_json` is set.** The pre-1.1.2 success heuristic conflated "page blocked" with "page readable but no JSON-LD" — both forced an LLM call. From 1.1.2, a `mode=auto` request with `schema_json` accepts A/B/C as success when the page returned 2xx and any structured signal (`json_ld`, `microdata_price`, or auto-detected `product`) was extracted. Callers that prefer the old always-escalate behaviour set `force_llm_extract: true` on the request body.

### Added

- `force_llm_extract: bool = False` field on `ScrapeRequest`. Reverts the v1.1.2 escalation behaviour change for callers that genuinely need the LLM to apply their custom schema even when A/B/C returned readable content.
- `tests/integration/test_image_smoke.sh` — Docker image smoke that boots the freshly-built image and asserts `/health`, `/version`, `/ready` (with `agent_runnable=true`), and a `POST /scrape mode=fetch` against `https://example.com`. Wired into `docker-release.yml` between the local build step and the publish step — the release tag is **never pushed if the smoke is red**. Catches the entire class of "image declared a capability that doesn't actually work" gaps that drove this release.

### Migration notes

- **Most consumers**: `docker compose pull scrapper-tool && docker compose up -d --force-recreate scrapper-tool` is enough. The default REST entrypoint is what the README documented all along.
- **MCP-mode users**: add `entrypoint: ["scrapper-tool-mcp"]` to your compose service, OR run with `--entrypoint scrapper-tool-mcp` on `docker run`. The `scrapper-tool-mcp` console script is unchanged.
- **Callers relying on `agent_installed` for capability checks**: switch to `checks.agent_runnable` in the `/ready` response. The old field is still emitted for backward compat but no longer governs the `status` field.
- **Callers that depended on `mode=auto` always reaching E1**: set `force_llm_extract: true` on the request body. Most callers don't and will see lower latency + lower LLM cost as a free upgrade.

## [1.1.1] - 2026-05-02

Security-only patch release. Resolves three Dependabot alerts on the `litellm` transitive dependency: SQL injection in proxy API key verification (critical, GHSA), SSTI in `/prompts/test`, and authenticated RCE via MCP stdio test endpoints. All three were fixed upstream in `litellm 1.83.7`.

### Removed

- `[skyvern-backend]` install extra. It was the only consumer of the vulnerable `litellm` versions, was already declared conflicting with `[full]` in `[tool.uv].conflicts`, and was never bundled in any published Docker image or recommended SDK install path. `skyvern>=1.0.32` itself has internally inconsistent transitive pins (requires both `litellm>=1.83.7` and `jsonschema>=4.25.1`, but `litellm>=1.83.7` pins `jsonschema==4.23.0`), so the extra cannot be re-locked at a safe version until upstream skyvern fixes its dep tree. No consumer impact — this was an opt-in alternative agent backend with no published install path that pulled it.

### Migration notes

- If you were using `pip install 'scrapper-tool[skyvern-backend]'` (no known consumers), pin `scrapper-tool<1.1.1` and continue using v1.1.0, or wait for an upstream skyvern release that fixes the transitive dep conflict.
- All other install paths (`scrapper-tool[full,agent,http]`, `[hostile]`, `[llm-agent]`, `[agent]`, `[http]`) are unaffected and behave identically to v1.1.0.

## [1.1.0] - 2026-05-02

Adds an **HTTP REST sidecar** so any service (not just MCP-aware LLM agents) can call scrapper-tool over plain JSON. The new `/scrape` endpoint runs the full A/B/C → E1 → E2 escalation ladder server-side, removing per-pattern decision logic from callers. The MCP server gains a matching `auto_scrape` tool and a structured-extraction shortcut on `fetch_with_ladder`. New `[http]` install extra and `scrapper-tool-serve` console script.

### Added

- M15 — **HTTP REST sidecar** (`scrapper_tool.http_server` + `scrapper-tool-serve` console script). FastAPI 3.1 server on port **5792** with seven endpoints:
  - `POST /scrape` — primary auto-escalating endpoint (A/B/C → E1 → E2). Returns `pattern_used` + `pattern_attempts` so callers can see what worked.
  - `POST /fetch` — Pattern A/B/C with optional Pattern B/C structured extraction (`extract_structured: true` adds `product`, `json_ld`, `microdata_price`).
  - `POST /extract` — Pattern E1 direct.
  - `POST /browse` — Pattern E2 direct.
  - `GET /health` — liveness.
  - `GET /ready` — readiness with detailed component checks (Ollama reachability, model availability, browser binary detection).
  - `GET /version` — version + installed-extras info.
  - Plus FastAPI-generated `/docs` (Swagger UI), `/redoc`, and `/openapi.json` (toggle off with `SCRAPPER_TOOL_HTTP_DOCS=0`).
- M15 — Optional `X-API-Key` auth (`SCRAPPER_TOOL_HTTP_API_KEY`) on POST endpoints; operational endpoints + docs always unauthenticated. Configurable CORS via `SCRAPPER_TOOL_HTTP_CORS_ORIGINS`.
- M15 — `[http]` install extra (`pip install scrapper-tool[http]`) — pulls FastAPI + uvicorn + PyYAML.
- M15 — `docker-compose.yml` `rest` profile: `docker compose --profile rest up -d scrapper-tool-rest` exposes the sidecar on port 5792.
- M15 — MCP `fetch_with_ladder` tool gains `extract_structured: bool = False` parameter — runs Pattern B + C in one tool call. Eliminates the common two-tool fetch+extract pattern for LLM agents.
- M15 — New MCP tool `auto_scrape(url, schema_json?, instruction?, model?, browser?, timeout_s?)` — same auto-escalation ladder as the HTTP `/scrape` endpoint. Recommended first tool for new MCP integrations.
- M15 — `scrapper_tool.errors.ConfigurationError(ScrapingError)` — raised when a required component is missing or misconfigured locally (browser binary not found, extra not installed, model not pulled). Maps to HTTP 503 with `{"error": "configuration_error"}`. Distinct from `AgentLLMError` (live connectivity).
- M15 — Auto-generated, committed OpenAPI 3.1 spec at [`docs/openapi/openapi.json`](docs/openapi/openapi.json) and [`docs/openapi/openapi.yaml`](docs/openapi/openapi.yaml). Generated by `scripts/dump_openapi.py`. CI guards against drift via the new `openapi-spec-check` job. Enables typed-client codegen for the affiliate service (`openapi-python-client` / `openapi-typescript-codegen`).
- M15 — Documentation:
  - [`docs/http-sidecar.md`](docs/http-sidecar.md) — full reference with quick start (3 commands), endpoint table, error codes, affiliate-service wiring example, and a dedicated "LLM reference" section with cross-references.
  - [`docs/agent-integration.md`](docs/agent-integration.md) — updated tool table for `auto_scrape` and the new `fetch_with_ladder` parameter.
  - [`docs/SETTINGS.md`](docs/SETTINGS.md) — new "HTTP REST sidecar" section with all `SCRAPPER_TOOL_HTTP_*` env vars.
  - [`docs/quickstart.md`](docs/quickstart.md) — populated from stub. Now covers Patterns A/B/C/E with copy-paste examples.
  - [`docs/index.md`](docs/index.md) — new HTTP sidecar entry in the table of contents.
  - [`.env.example`](.env.example) — new HTTP server section.
- M15 — CI: new `openapi-spec-check` job verifies the committed spec stays in sync with the code; test matrix entry `dev,full,agent,http` exercises the full HTTP server path.

### Changed

- `AgentConfig.max_steps` default raised from `20` to `50` to handle deeper E2 workflows out of the box. Override via `SCRAPPER_TOOL_AGENT_MAX_STEPS` if you want the old behaviour.
- MCP `agent_browse` tool default `max_steps` raised from `30` to `50` for parity with `AgentConfig`.
- MCP `FastMCP(instructions=...)` updated to mention `auto_scrape` as the recommended first tool.

### Migration notes

- **No breaking changes.** The new `extract_structured` parameter on the MCP `fetch_with_ladder` tool defaults to `False`, preserving existing callers' return shapes.
- If you currently call multiple endpoints by hand to escalate (e.g. `fetch_with_ladder` then `agent_extract` on 422), switch to the unified `/scrape` HTTP endpoint or `auto_scrape` MCP tool for a simpler integration.
- The bumped `max_steps` default is a behavioural change but only affects E2 calls that previously hit the 20-step ceiling — those return more data now instead of `error="no-match"`.

## [1.0.0] - 2026-05-02

First stable release. Adds **Pattern E** — local-LLM-driven scraping for any protected site — and ships a unified Docker image / SDK install (`[full]`) that bundles every pattern in one environment. Zero API cost: the LLM runs externally (Ollama / LM Studio / llama.cpp / vLLM) and the lib calls out to it.

The public API (`scrapper_tool.{request_with_ladder, hostile_client, agent_extract, agent_browse, agent_session, AgentResult, AgentConfig, errors.*}`) and the MCP tool surface (`fetch_with_ladder`, `extract_product`, `extract_microdata_price`, `canary`, `agent_extract`, `agent_browse`) are now considered stable under SemVer.

### Added

- M14 — `scrapper_tool.agent` package + `patterns/e.py` re-export shim. Two modes:
  - `agent_extract(url, schema, …)` — E1: render with stealth browser + 1 LLM call to produce structured JSON. Default for "scrape any data". Backed by Crawl4AI.
  - `agent_browse(url, instruction, …)` — E2: multi-step LLM-driven agent loop for interactive tasks (login, paginate, dynamic forms). Backed by browser-use.
  - `agent_session()` async context manager for batched calls with a warm config.
- M14 — Five-backend stealth browser stack (`scrapper_tool.agent.backends.browser`): **Camoufox** (default — ~0% headless detection on 2026 benchmarks), Patchright (fast mode), Zendriver, Botasaurus, Scrapling.
- M14 — Multi-backend LLM (`scrapper_tool.agent.backends.llm`): Ollama (default), llama.cpp / vLLM / generic OpenAI-compat. Pre-flight `/api/tags` probe at session start so misconfiguration fails fast.
- M14 — Two-tier free OSS captcha cascade (`scrapper_tool.agent.backends.captcha`): Tier 0 Camoufox auto-pass → Tier 1 [Theyka/Turnstile-Solver](https://github.com/Theyka/Turnstile-Solver). Optional paid Tier 2 (CapSolver, NopeCHA, 2Captcha) auto-engages when `SCRAPPER_TOOL_CAPTCHA_KEY` is set. Disclaimer in docs: no OSS solver matches CapSolver's coverage of hCaptcha v3 / reCAPTCHA v3 / Funcaptcha / DataDome.
- M14 — Humanlike behavior layer (`scrapper_tool.agent.backends.behavior`): jittered keystrokes (log-normal 60–180 ms median), bezier mouse paths, variable scroll cadence. Defeats DataDome behavioral detection. `fast` / `off` policies for unprotected sites.
- M14 — Per-session Browserforge fingerprint generator (`scrapper_tool.agent.backends.fingerprint`) for non-Camoufox backends.
- M14 — MCP server gains two new tools: `agent_extract` and `agent_browse`. Same lazy-import + helpful "extra not installed" error envelope as the `[hostile]`/`[agent]` flow. Body, screenshot, and DOM-snippet truncation to bound MCP context.
- M14 — Agent error hierarchy: `AgentError`, `AgentTimeoutError`, `AgentBlockedError` (multi-inherits `BlockedError` for backward compat), `AgentLLMError`, `AgentSchemaError`, `CaptchaSolveError`.
- M14 — `[full]` extra: bundles `[hostile]` + `[llm-agent]` + `[turnstile-solver]` so all five patterns coexist. Uses `[tool.uv] override-dependencies = ["lxml>=6.0.3"]` to coerce Scrapling (`lxml>=6`) and Crawl4AI (`lxml~=5.3`) onto a single resolved lxml. uv-only.
- M14 — Single Docker image (`Dockerfile`) bundling Pattern A/B/C/D/E + MCP server. Built on `[full,agent]`. Docker-compose ships the image talking to an external LLM via `host.docker.internal` (Ollama / LM Studio / llama.cpp / vLLM). Image does NOT bundle an LLM. `INSTALL_CAMOUFOX=1` build arg bakes in Camoufox's patched Firefox (+300 MB).
- M14 — `docker-release.yml` workflow publishes the image to GHCR (`ghcr.io/valerok/scrapper-tool`) on every `v*.*.*` tag with `<version>`, `<major>.<minor>`, and `latest` tags.
- M14 — `scripts/e2e/bench_model.py` + `scripts/e2e/compare_benches.py` — benchmark harness that runs E1/E2 trials against the loaded LM Studio model and produces a side-by-side markdown comparison report. Used in CI hand-off to validate model swaps.
- M14 — `scripts/e2e/test_mcp_session.py` + `test_mcp_session_http.py` — sample MCP-client SDK scripts that exercise every advertised tool over stdio (in-container) and streamable-HTTP transports.
- M14 — `live-agent.yml` GitHub workflow — manual-dispatch live canary running `tests/integration/test_agent_live.py` against the image, auto-opens issue on regression.
- M14 — Documentation:
  - [`docs/patterns/e-llm-agent.md`](docs/patterns/e-llm-agent.md) — when to use which mode, hardware sizing, captcha disclaimer, ToS notes.
  - [`docs/SETTINGS.md`](docs/SETTINGS.md) — full env-var reference, where settings go when used as a library, install-extras matrix.
  - [`.env.example`](.env.example) — drop-in starter file with every variable annotated.
  - README extended with capability matrix, MCP runtime + Docker run guide, external-LLM (LM Studio / llama.cpp / vLLM / remote Ollama) wiring table.
- M14 — Tests: 21 new test files (`tests/unit/test_agent_*.py`, `tests/integration/test_agent_live.py`), browser-use / Crawl4AI all mocked so unit tests run in the default `[dev]` install. **247 tests pass**, 86.7% coverage.

### Fixed
- M14 — `agent_extract` for object schemas with a single top-level array property: smaller LLMs (e.g. qwen3-vl-8b) sometimes return the flat list `[item, item, …]` directly instead of wrapping it in `{key: [items]}`. `_unwrap_crawl4ai_singleton` now detects this shape and re-wraps to match the schema. Discovered via the new bench harness comparing gemma-4-e4b vs qwen3-vl-8b.
- M14 — Switched `browser_use` LLM bridge from langchain wrappers to `browser_use.llm.{ollama,openai}.chat.*` native classes; browser-use 0.5+ rejects langchain chat objects with `ValueError: invalid llm`.

### Changed
- Bumped to `v1.0.0` (graduating from alpha — public API and MCP tool surface are now stable under SemVer). Default `AgentConfig` model is `qwen3-vl:8b` (May 2026 SOTA for agentic UI grounding at 16 GB VRAM).
- `[hostile]` extra now requests `scrapling[fetchers]>=0.3` (was `scrapling>=0.3`) so `StealthyFetcher` actually loads — Scrapling 0.4 split browser deps into a `[fetchers]` extra. This was a latent runtime-only failure before.
- CI matrix extended to four extras combinations: `[dev,agent]`, `[dev,hostile,agent]`, `[dev,llm-agent,agent]`, `[dev,full,agent]`.

### Removed
- Bundled Ollama service from `docker-compose.yml`. The container always calls an external LLM endpoint via `host.docker.internal` (or a remote URL) — a deliberate simplification.

## [0.2.0] - 2026-05-01

Adds an optional MCP server so LLM agents (Claude, OpenClaw, Hermes Agent, AutoGen, LangChain) can drive the scraper directly. Last milestone of the M0–M13 roadmap.

### Added
- M13 — MCP server (`scrapper_tool.mcp`) + `scrapper-tool-mcp` console script. Lazy-imports the `mcp` SDK; missing-extra error surfaces a useful install hint. Four tools exposed:
  - `fetch_with_ladder(url, method?, use_curl_cffi?)` — issues an HTTP request through the four-profile impersonation ladder; returns `{status, body (≤64 KB), winning_profile, blocked, error}`.
  - `extract_product(html, base_url?)` — parses schema.org Product+Offer via extruct; returns ProductOffer dict or null.
  - `extract_microdata_price(html)` — parses `<meta itemprop="price">` + `priceCurrency`; returns `{price, currency}` or null.
  - `canary(url, profiles?)` — walks the impersonation ladder; returns the same JSON shape as the CLI's `--json` mode.
- M13 — `[agent]` optional extra now pulls `mcp>=1.2`. Empty-extra placeholder (M0/M8.5) replaced.
- M13 — Body truncation at 64 KB so a single fetch can't blow an agent's context window. `truncated: true` flag signals when this happened.
- M13 — `docs/agent-integration.md` — comprehensive integration guide covering Claude Desktop / Claude Code / Anthropic SDK + mcp-use / OpenClaw / Hermes / AutoGen / LangChain. Security section codifies trust-boundary handling (the consuming agent's permission model gates user-data-bearing fetches; the lib doesn't bundle auth).
- M13 — 15 MCP tests (4 tool dispatch tests with FakeCurlSession-mocked HTTP, 2 truncation tests, 3 main-entrypoint tests, lazy-import safety, +6 edge cases). Coverage on `mcp.py` 86%.
- M11.5 — Live-canary GitHub Actions workflow (`.github/workflows/live-canary.yml`). Daily cron at 04:17 UTC + `workflow_dispatch`. Three jobs (smoke / Pattern A ladder / Pattern B extraction) probe stable public URLs (`example.com`, `httpbin.org/anything`, `schema.org/Product`); on failure, a fourth job opens (or comments on) a `live-canary-failed` GitHub issue with dedup so we don't get one issue per failed run.
- M11.5 — `tests/integration/test_live_probes.py` — three opt-in tests gated by `@pytest.mark.live` + `SCRAPPER_TOOL_LIVE=1` env var. Default `pytest` invocation skips them; the live-canary workflow runs them with the env var set. CI matrix unaffected.
- M11.5 — `tests/canary_targets.yaml` — append-only, dated registry of canary URLs. Discipline: never edit historical URLs in place; add a new row above and leave the predecessor as audit trail.
- M12 — Quarterly review checklist in `CONTRIBUTING.md` — four numbered actions (re-run canary, audit `docs/research/`, audit `do-not-adopt.md`, bump MCP SDK pin) the maintainer runs each quarter to keep the lib aligned with the moving scraping landscape.

## [0.1.0] - 2026-04-30

First public release. Covers Pattern A/B/C/D extraction primitives, the four-profile anti-bot impersonation ladder, deterministic fixture-replay testing, the generic `Adapter` Protocol, and a `scrapper-tool canary` CLI.

### Added
- M0 — repo bootstrap: `pyproject.toml`, MIT `LICENSE`, README, governance files (`CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`), CI workflow (`.github/workflows/ci.yml` — ruff + mypy --strict + pytest + pip-audit on py3.12/3.13/3.14 matrix), tag-triggered PyPI release workflow (`.github/workflows/release.yml`, OIDC trusted-publisher).
- `[project.optional-dependencies]` placeholders for `hostile` (Scrapling) and `agent` (MCP — populated in M13).
- M1 — HTTP core extracted from PartsPilot's `affiliate-service`: `scrapper_tool.http.vendor_client()` (httpx + curl_cffi backends, async context manager) and `scrapper_tool.http.request_with_retry()` (3 attempts, exponential backoff with ±25% jitter, retries 429/5xx/transport errors, no-retry on 4xx ≠ 429, X-Request-ID injection).
- M1 — Exception hierarchy: `ScrapingError` (base), `VendorHTTPError`, `VendorUnavailable` (alias), `BlockedError`, `ParseError`. `BlockedError` and `ParseError` deliberately do NOT inherit from `VendorHTTPError` — circuit breakers should catch one but not the others.
- M1 — Optional `structlog` integration via `scrapper_tool._logging.get_logger()`; falls back to a stdlib `logging` adapter that accepts the same `key=value` kwarg shape.
- M1 — Top-level re-exports: `scrapper_tool.{vendor_client, request_with_retry, VendorHTTPError, BlockedError, ParseError, ScrapingError, VendorUnavailable, VendorHTTPClient}`.
- M2 — Anti-bot impersonation ladder (`scrapper_tool.ladder`): `IMPERSONATE_LADDER = ("chrome133a", "chrome124", "safari18_0", "firefox135")` and `request_with_ladder(method, url, ...)` walking it top-to-bottom on 403/503. First profile to return ≠403/503 wins; all-403 raises `BlockedError` with a "escalate to Pattern D" message. Each ladder step opens a fresh `curl_cffi.AsyncSession` (one-shot per profile, sessions pinned to a single fingerprint). Logs winning profile via the structured logger (`ladder.profile_won` / `ladder.profile_blocked`).
- M2 — Re-exported at top level: `scrapper_tool.{IMPERSONATE_LADDER, request_with_ladder}`.
- M2 — 9 ladder unit tests (happy path, 403→200 fallback, 503 rotate-like-403, safari wins when chrome burns, all-403 raises, custom ladder, empty ladder ValueError, default-ladder shape, header propagation). Uses an inline `_FakeCurlSession` lifted to `scrapper_tool.testing` in M6.
- M3 — Pattern B helper (`scrapper_tool.patterns.b`): `extract_product_offer(html, base_url=None)` returns a normalised `ProductOffer` Pydantic model from any of JSON-LD / microdata / RDFa Product blocks. Handles top-level Products, Products nested inside `@graph`, multi-offer lists (takes first), price/currency nested inside `priceSpecification`, brand-as-dict-or-string, image-as-list-or-dict, all `gtin{,8,12,13,14}` variants. Powered by `extruct.extract(..., uniform=True)` so one walker covers all three syntaxes.
- M3 — `ProductOffer` model fields: `name`, `sku`, `mpn` (often the OEM in automotive use cases), `gtin`, `brand`, `description`, `image`, `price` (Decimal), `currency` (ISO 4217), `availability` (raw schema.org URI), `url`. `model_config = {"extra": "ignore"}` so vendors adding fields don't break parsing.
- M3 — 10 Pattern B unit tests (JSON-LD top-level, JSON-LD inside @graph, offers as list, priceSpecification fallback, microdata, brand-as-string, no-Product-block returns None, plain HTML returns None, base_url propagation, extra-keys ignored).
- M4 — Pattern C helper (`scrapper_tool.patterns.c`): `extract_microdata_price(html) -> tuple[Decimal, str] | None` for sites that ship `<meta itemprop="price"> + <meta itemprop="priceCurrency">` schema.org microdata anchors (preferred — stable across CSS reshuffles); `extract_via_selectors(html, *, price_selector, currency_selector=None, default_currency=None)` for last-resort bespoke CSS selectors. Backed by `selectolax` (lexbor backend; 30-40× faster than BeautifulSoup at our fetch volumes).
- M4 — Internal `_coerce_decimal` strips common currency glyphs (`$`, `€`, `£`, `₪`, `¥`) and US/UK thousands-separator commas before parsing. European decimal-comma is NOT supported by default — vendor-specific normalisation is the consumer's job.
- M4 — 21 Pattern C unit tests (microdata via `<meta>` content attribute, microdata via text fallback, price-without-currency returns None, missing microdata returns None, selector with default_currency, selector with currency_selector, selector with `data-price` attribute preferred, missing element returns None, ValueError on no-currency-source, glyph stripping for 6 currency symbols, thousands-separator stripping, unparseable input returns None).
- M5 — Pattern D helper (`scrapper_tool.patterns.d.hostile_client`): async context manager wrapping Scrapling's `StealthyFetcher` for Cloudflare Turnstile / Akamai EVA / Distil-class hostile sites. Lazy-imports `scrapling` so consumers without the `[hostile]` extra installed see a useful `ImportError` with install hint rather than `ModuleNotFoundError` at import time. Forwards `headless`, `block_resources`, `timeout`, and arbitrary `extra_kwargs` to the fetcher; supports both async (`aclose`) and sync (`close`) lifecycle on exit.
- M5 — 5 Pattern D unit tests (`ImportError` raised when `[hostile]` not installed, fetcher yielded + closed on exit, `extra_kwargs` propagate, sync-close fallback for older Scrapling versions, module docstring readable without scrapling installed). Real Scrapling integration deferred to live-probe tests (`tests/integration/test_live_probes.py`, `live` marker, opt-in).
- M6 — Test helpers (`scrapper_tool.testing`): `FakeCurlSession` (drop-in mock for `curl_cffi.AsyncSession` because `respx` doesn't intercept it), `FakeResponse` (minimal duck-typed response), `replay_fixture(path, parser)` (load fixture file from disk and feed to a parser), `assert_pydantic_snapshot(obj, path, *, write_if_missing=True)` (golden-snapshot diff for Pydantic models with first-run seeding).
- M6 — Refactored `tests/unit/test_ladder.py` to use the canonical `FakeCurlSession` (M2's inline mock removed; replaced with the import).
- M6 — 12 meta-tests in `tests/unit/test_testing_helpers.py` covering FakeResponse construction, FakeCurlSession reset/configuration/calls-tracking, replay_fixture text loading, snapshot first-run-write / pass-on-match / fail-on-drift / write_if_missing=False semantics. 100% coverage on `testing.py`.
- M5.5 — Filled `docs/research/2026-04-30-landscape.md` (~250 lines, 19 numbered sources). Eight sections: TLS-impersonation libraries, browser-stealth tools, anti-bot platforms in 2026, LLM-assisted scraping, HTML parsing libraries, structured-data extraction, what's deliberately missing from the lib, and a refresh policy that makes successor landscape docs append-only history rather than edits-in-place.

- M7 — Generic `Adapter[QueryT, ResultT]` Protocol (`scrapper_tool.adapter`). Structural typing with `runtime_checkable` so `isinstance(obj, Adapter)` works without inheritance. Required surface: `vendor_id: str` attribute + `async search(query)` + `async fetch_detail(url)`. Doc-strings codify the error-bubbling contract (VendorHTTPError → breaker trips; BlockedError → escalate to Pattern D; ParseError → don't trip breaker, parser drift bug). Re-exported as `scrapper_tool.Adapter`.
- M7 — 6 Protocol tests: complete impl satisfies isinstance, missing method fails, missing field fails, search round-trip, fetch_detail round-trip, fetch_detail returns None for missing URL.
- M8 — `scrapper-tool canary` CLI (`scrapper_tool.canary` module + `[project.scripts]` entry). Walks the impersonation ladder against a target URL, reports which profile won (or all-blocked). Designed for cron / GitHub Actions to surface "chrome133a is starting to 403" before any consumer adapter notices. Flags: `--profiles chrome133a,chrome124,...` (custom ladder), `--timeout` (per-request), `--proxy`, `--json` (machine-readable output). Exit codes: 0 success, 1 all-blocked, 2 error. Public API: `run_canary()` (programmatic) + `probe_profile()` (single-profile probe).
- M8 — 12 canary unit tests covering happy-path (first profile wins, others skipped), 403 fallback (rotates), all-blocked (exit_code=1), empty ladder ValueError, custom ladder, text mode, JSON mode parseable, --profiles override, exit codes, --help, no-subcommand argparse error, malformed --profiles flag.

### Fixed
- CI: `pip-audit --skip-editable` so the build doesn't try to look up `scrapper-tool` itself on PyPI before v0.1.0 ships.

### Notes
- Initial milestone scope and decision log live in [`docs/research/2026-04-30-landscape.md`](docs/research/2026-04-30-landscape.md) (filled in during M5.5).

### Notes
- Initial milestone scope and decision log live in [`docs/research/2026-04-30-landscape.md`](docs/research/2026-04-30-landscape.md) (filled in during M5.5).
