# Tool catalog

The capabilities a project may need, and the kinds of tool that cover them. When `tools.local.md` exists, suggest from it: it lists your own machine's tools and is not committed. Otherwise suggest from this list. Before you offer a tool, check that it is installed or reachable.

| Capability | Kinds of tool | Ask about |
|---|---|---|
| Voice (TTS) | a TTS API, or a local TTS model | language and accent, voice, cost |
| Images | an image-generation API or skill | style, references, cost |
| Video | HTML-to-video renderers, ffmpeg | length, format, render time |
| Sound | licensed SFX and music libraries | licence, credits |
| Browser | Playwright, a browser-control extension or MCP | whether it needs a logged-in session |
| Web data | official APIs, scrapers such as yt-dlp | rate limits, terms of use |
| Code hosting | `gh`, the platform API | account, visibility |
| UI design | a design skill or a component library | brand rules |
| Writing | copy, script or marketing skills | language, tone |
| Publishing | platform APIs, browser automation | which account posts |
| Notify | Slack, Discord or email webhooks | where the results land |
| Tests | Playwright, the project's test runner | which runtime has it |
| Subagents | the agent tool | how many can run at once |

`tools.local.md` uses this table shape, with the columns Capability, Tool, Kind, Access and Note.
