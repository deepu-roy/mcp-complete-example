"""
Recipe Assistant - LLM Agent (LangChain)
=========================================
Ask natural language questions; the agent picks tools, calls the MCP server,
and synthesises a plain-English answer.

LLM backends (switch by uncommenting):
  • Ollama  qwen3:8b  — default  (requires: ollama serve)
  • OpenAI  gpt-4o-mini          (requires: OPENAI_API_KEY)

Transport modes:
  stdio (default)  — spawns the server as a subprocess automatically
  streamable-HTTP  — connects to a running HTTP server

Run:
    python llm_agent.py                          # stdio, interactive
    python llm_agent.py --demo                   # stdio, scripted demo
    python llm_agent.py --http                   # HTTP, interactive  (server must be running)
    python llm_agent.py --http --url http://...  # HTTP, custom URL
    python llm_agent.py --http --demo            # HTTP, scripted demo
"""

import argparse
import asyncio
import logging
import sys
from contextlib import asynccontextmanager

import httpx
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamablehttp_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from langchain_core.callbacks import BaseCallbackHandler

DEFAULT_HTTP_URL = "http://127.0.0.1:8000/mcp"

# ── LLM: Ollama (primary) ────────────────────────────────────────────────────
from langchain_ollama import ChatOllama

llm = ChatOllama(model="qwen3:8b", temperature=0)

# ── LLM: OpenAI (alternative — uncomment & comment out the block above) ──────
# from langchain_openai import ChatOpenAI
# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
# ─────────────────────────────────────────────────────────────────────────────
# Suppress INFO logs from MCP internals
logging.basicConfig(level=logging.WARNING)


SYSTEM = (
    "You are a helpful Recipe Assistant. Use the available tools to answer "
    "the user's question. Call as many tools as needed, then give a clear, "
    "friendly summary — don't just return raw JSON."
)


# ── Colours ───────────────────────────────────────────────────────────────────


class C:
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    ENDC = "\033[0m"


def hdr(t):
    print(f"\n{C.BOLD}{C.CYAN}{'─' * 60}\n  {t}\n{'─' * 60}{C.ENDC}\n")


def ok(t):
    print(f"{C.GREEN}✅  {t}{C.ENDC}")


def err(t):
    print(f"{C.RED}❌  {t}{C.ENDC}")


def info(t):
    print(f"{C.CYAN}ℹ   {t}{C.ENDC}")


# ── Tool-call logger callback ─────────────────────────────────────────────────


class ToolCallLogger(BaseCallbackHandler):
    def on_tool_start(self, serialized: dict, input_str: str, **kwargs):
        name = serialized.get("name", "unknown")
        print(
            f"{C.YELLOW}  🔧 calling {C.BOLD}{name}{C.ENDC}{C.YELLOW}  args: {input_str}{C.ENDC}"
        )

    def on_tool_end(self, output: str, **kwargs):
        preview = str(output)
        if len(preview) > 150:
            preview = preview[:150] + "…"
        print(f"{C.CYAN}  ↳ {preview}{C.ENDC}")


# ── Connection-error detection ────────────────────────────────────────────────

def _is_connection_error(exc: BaseException) -> bool:
    """Return True if exc (or any cause inside an ExceptionGroup) is a lost-connection error."""
    # Unwrap anyio ExceptionGroup (Python 3.11+ BaseExceptionGroup / exceptiongroup package)
    if hasattr(exc, "exceptions"):
        return any(_is_connection_error(e) for e in exc.exceptions)
    if isinstance(exc, (httpx.ConnectError, httpx.RemoteProtocolError,
                        ConnectionError, ConnectionResetError, OSError,
                        EOFError, BrokenPipeError)):
        return True
    msg = str(exc).lower()
    return any(kw in msg for kw in ("connection", "closed", "refused", "broken pipe", "eof"))


# ── Agent ─────────────────────────────────────────────────────────────────────


async def ask(agent, question: str) -> bool:
    """Send one question through the agent and print the answer.

    Returns False if the server connection was lost (caller should stop the loop).
    """
    print(f"\n{C.BOLD}You:{C.ENDC} {question}")
    print(C.YELLOW + "·" * 60 + C.ENDC)

    try:
        result = await agent.ainvoke(
            {"messages": [{"role": "user", "content": question}]},
            config={"callbacks": [ToolCallLogger()]},
        )
        print(f"\n{C.GREEN}{C.BOLD}Assistant:{C.ENDC}\n{result['messages'][-1].content}\n")
        return True
    except BaseException as exc:
        if _is_connection_error(exc):
            err("Server connection lost — restart the server and re-run the agent.")
            return False
        err(f"Agent error: {exc}")
        return True  # non-fatal: keep the loop alive for the next question


DEMO_QUESTIONS = [
    "Search for a pasta recipe, get the details of the first result, "
    "and suggest a wine pairing for it.",
    "I have a recipe for 4 people that needs 2 cups of flour. "
    "How much do I need for 10 people, and what is that in ml?",
    "Get me a random recipe and estimate its roasting time at 375°F "
    "assuming the protein weighs about 3 lbs.",
    "What are my saved favourite recipes and my dietary restrictions?",
]

EXAMPLES = [
    "Find a chicken recipe and suggest a wine pairing",
    "Convert 3 cups to ml and scale it from 4 to 7 servings",
    "What random recipe can I cook tonight?",
    "How long to roast a 5-lb chicken at 350°F?",
    "Search for vegetarian lentil recipes and show me the first one",
]


@asynccontextmanager
async def mcp_session(use_http: bool, url: str):
    """Yield an initialised MCP ClientSession for either transport."""
    if use_http:
        info(f"Transport: streamable-HTTP  →  {url}")
        async with streamablehttp_client(url) as (read, write, _):
            async with ClientSession(read, write) as session:
                await session.initialize()
                yield session
    else:
        info("Transport: stdio  (spawning server subprocess)")
        server_params = StdioServerParameters(
            command="python",
            args=["../server/recipe_server.py"],
        )
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                yield session


async def main():
    parser = argparse.ArgumentParser(description="Recipe Assistant LLM Agent")
    parser.add_argument("--http", action="store_true",
                        help="Connect via streamable-HTTP instead of stdio")
    parser.add_argument("--url", default=DEFAULT_HTTP_URL,
                        help=f"Server URL when using --http (default: {DEFAULT_HTTP_URL})")
    parser.add_argument("--demo", action="store_true",
                        help="Run scripted multi-tool demo instead of interactive chat")
    args = parser.parse_args()

    try:
        async with mcp_session(args.http, args.url) as session:
            tools = await load_mcp_tools(session)
            agent = create_agent(llm, tools=tools, system_prompt=SYSTEM)

            hdr("🍽️  RECIPE ASSISTANT — LLM AGENT")
            ok(f"Connected — {len(tools)} MCP tools loaded as LangChain tools")
            info(f"LLM: {llm.model}")

            if args.demo:
                hdr("🎬 SCRIPTED DEMO")
                for q in DEMO_QUESTIONS:
                    connected = await ask(agent, q)
                    if not connected:
                        break
                    input(f"{C.BOLD}  Press Enter for next question…{C.ENDC}\n")
                else:
                    ok("Demo complete!")
                return

            # Interactive loop
            print(
                f"Type {C.BOLD}examples{C.ENDC} for ideas, "
                f"{C.BOLD}exit{C.ENDC} to quit.\n"
            )

            while True:
                try:
                    line = input(f"{C.BOLD}You> {C.ENDC}").strip()
                except (EOFError, KeyboardInterrupt):
                    break

                if not line:
                    continue
                if line.lower() in {"exit", "quit", "q"}:
                    break
                if line.lower() == "examples":
                    print()
                    for ex in EXAMPLES:
                        print(f"  {C.CYAN}• {ex}{C.ENDC}")
                    print()
                    continue

                connected = await ask(agent, line)
                if not connected:
                    break  # connection is gone — no point continuing

    except BaseException as exc:
        # Suppress the ExceptionGroup/cleanup noise that cascades after a
        # connection loss already reported inside ask(). Re-raise anything else.
        if not _is_connection_error(exc):
            raise

    print(f"\n{C.GREEN}Goodbye!{C.ENDC}\n")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nInterrupted.\n")
        sys.exit(0)
