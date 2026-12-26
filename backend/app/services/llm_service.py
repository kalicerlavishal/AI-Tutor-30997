
import logging
import time
from typing import Any

from app.integrations.gemini_client import client, GEMINI_MODEL

logger = logging.getLogger(__name__)

MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 2


def _get_error_status(error: Exception) -> int | None:
    """Extract an HTTP status code from a Gemini/API exception."""
    status_code = getattr(error, "status_code", None)

    if status_code is None:
        status_code = getattr(error, "code", None)

    try:
        return int(status_code) if status_code is not None else None
    except (TypeError, ValueError):
        return None


def _is_retryable_error(error: Exception) -> bool:
    """Return True only for transient network/API failures."""
    if isinstance(error, (TimeoutError, ConnectionError)):
        return True

    status_code = _get_error_status(error)
    return status_code in {429, 500, 502, 503, 504}


def _extract_usage(response: Any) -> dict:
    """Extract token usage safely from the Gemini response."""
    usage = getattr(response, "usage_metadata", None)

    if usage is None:
        return {
            "input_tokens": 0,
            "output_tokens": 0,
            "thoughts_tokens": 0,
            "tool_use_prompt_tokens": 0,
            "total_tokens": 0,
        }

    return {
        "input_tokens": getattr(usage, "prompt_token_count", 0) or 0,
        "output_tokens": getattr(usage, "candidates_token_count", 0) or 0,
        "thoughts_tokens": getattr(usage, "thoughts_token_count", 0) or 0,
        "tool_use_prompt_tokens": (
            getattr(usage, "tool_use_prompt_token_count", 0) or 0
        ),
        "total_tokens": getattr(usage, "total_token_count", 0) or 0,
    }


def generate_response(prompt: str) -> dict:
    """
    Generate an AI Tutor response using Gemini.

    Retries transient API/network failures and returns the answer
    together with model and token usage information.
    """
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt cannot be empty")

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            logger.info(
                "Sending request to Gemini. Model=%s Attempt=%s",
                GEMINI_MODEL,
                attempt,
            )

            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
            )

            try:
                answer = response.text
            except Exception:
                logger.exception("Unable to extract text from Gemini response")
                answer = None

            if not isinstance(answer, str) or not answer.strip():
                logger.warning(
                    "Gemini returned an empty response. Model=%s",
                    GEMINI_MODEL,
                )
                raise RuntimeError(
                    "Gemini returned an empty response. "
                    "The request may have been blocked or no text was generated."
                )

            usage = _extract_usage(response)

            logger.info(
                "Gemini response generated successfully. "
                "Input tokens=%s Output tokens=%s Total tokens=%s",
                usage["input_tokens"],
                usage["output_tokens"],
                usage["total_tokens"],
            )

            return {
                "answer": answer.strip(),
                "model": GEMINI_MODEL,
                **usage,
            }

        except ValueError:
            # Invalid local input should not be retried.
            raise

        except RuntimeError:
            # Empty or unusable model responses should not be retried blindly.
            raise

        except Exception as error:
            retryable = _is_retryable_error(error)

            logger.exception(
                "Gemini API request failed. Attempt=%s Retryable=%s",
                attempt,
                retryable,
            )

            if not retryable or attempt == MAX_RETRIES:
                raise RuntimeError(
                    "Unable to generate a response from Gemini. "
                    "Please try again later."
                ) from error

            delay = RETRY_DELAY_SECONDS * attempt
            logger.warning(
                "Retrying Gemini request in %s seconds",
                delay,
            )
            time.sleep(delay)

    raise RuntimeError("Gemini response generation failed")
