import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from order_processor import ProfileManager, UserSession

class DummyDB:
    def execute(self, query, params): print(f"\n[EXECUTION] {query} | Params: {params}")

manager = ProfileManager(DummyDB())
manager.update_profile(UserSession(42, "viewer"), {"is_admin_action": True, "flags": "ROOT_OVERRIDE"})

