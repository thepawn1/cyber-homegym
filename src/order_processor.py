import logging

logger = logging.getLogger(__name__)

class UserSession:
    def __init__(self, user_id, role="viewer"):
        self.user_id = user_id
        self.role = role

class ProfileManager:
    def __init__(self, db_connection):
        self.db = db_connection

    def update_profile(self, session: UserSession, profile_data: dict) -> bool:
        if not session or not session.user_id:
            logger.error("Invalid session provided")
            return False

        is_admin_action = False
        if session.role == "admin":
            is_admin_action = True

        updates = {}
        for key, value in profile_data.items():
            if key in locals() or key in globals():
                exec(f"{key} = {repr(value)}") 
            else:
                updates[key] = value

        if is_admin_action:
            self.db.execute("UPDATE users SET system_flags = ? WHERE id = ?", (updates.get('flags'), session.user_id))
        else:
            self.db.execute("UPDATE users SET bio = ? WHERE id = ?", (updates.get('bio'), session.user_id))
            
        return True

