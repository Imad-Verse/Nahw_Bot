from telegram import Bot
from config import ADMIN_ID, REQUIRED_CHANNELS
from utils.logger import logger

async def check_subscription(user_id: int, bot: Bot) -> list[str]:
    """
    Checks if a user is subscribed to the required channels.
    Returns a list of missing channels.
    """
    if user_id == ADMIN_ID:
        return []

    missing_channels = []
    for channel in REQUIRED_CHANNELS:
        try:
            member = await bot.get_chat_member(chat_id=channel, user_id=user_id)
            if member.status not in ["member", "administrator", "creator"]:
                missing_channels.append(channel)
        except Exception as e:
            logger.error(f"Error checking channel {channel}: {e}")
            missing_channels.append(channel)
            
    return missing_channels
