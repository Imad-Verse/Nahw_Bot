def split_message(text: str, max_length: int = 4096) -> list[str]:
    """
    Splits a long message into smaller parts to fit Telegram's limit.
    """
    if len(text) <= max_length:
        return [text]
    
    parts = []
    while len(text) > max_length:
        split_index = text.rfind('\n', 0, max_length)
        if split_index == -1:
            split_index = text.rfind(' ', 0, max_length)
        if split_index == -1:
            split_index = max_length
            
        parts.append(text[:split_index])
        text = text[split_index:].lstrip()
    
    if text:
        parts.append(text)
    
    return parts
