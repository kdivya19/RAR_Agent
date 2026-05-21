import re
import time


def get_response_text(response) -> str:
    content = response.content
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("text"):
                parts.append(block["text"])
            else:
                parts.append(str(block))
        return "\n".join(parts)
    return str(content) if content is not None else ""


def invoke_llm(llm, messages, max_retries: int = 5) -> str:
    last_error = None
    for attempt in range(max_retries):
        try:
            return get_response_text(llm.invoke(messages))
        except Exception as e:
            last_error = e
            err = str(e)
            if "429" in err or "RESOURCE_EXHAUSTED" in err:
                time.sleep(min(60, 15 * (attempt + 1)))
                continue
            raise
    raise RuntimeError(
        "Gemini API rate limit exceeded (free tier ~20 requests/day per model). "
        "Wait a few minutes, try again later, or set GEMINI_MODEL to another model in .env. "
        f"Details: {last_error}"
    ) from last_error


def needs_more_research(analysis_text: str) -> bool:
    return bool(
        re.search(r"NEED_MORE_RESEARCH\s*=\s*True", analysis_text, re.IGNORECASE)
    )
