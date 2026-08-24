import re


def clean_text(text):

    if text is None:
        return ""

    text = str(text)

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


def truncate_text(
    text,
    max_length=3000
):

    text = clean_text(text)

    if len(text) <= max_length:
        return text

    return (
        text[:max_length]
        + "..."
    )


def safe_value(
    value,
    default="Not specified"
):

    if value is None:
        return default

    value = str(value).strip()

    if not value:
        return default

    return value