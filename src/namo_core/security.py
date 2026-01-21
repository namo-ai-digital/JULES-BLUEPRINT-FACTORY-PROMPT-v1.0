from typing import List

class SecurityKernel:
    """
    Enforces system constraints and security protocols.
    (Previously 'forbidden-core')
    """
    def __init__(self):
        self.forbidden_keywords = ["shutdown", "delete_all", "override_prime"]
        self.access_level = "standard"

    def validate_command(self, command: str) -> bool:
        """
        Checks if a command is permissible.
        """
        for keyword in self.forbidden_keywords:
            if keyword in command.lower():
                return False
        return True

    def elevate_privileges(self, key: str) -> bool:
        """
        Attempts to elevate privileges.
        """
        # Placeholder logic
        if key == "MASTER_KEY_SEQUENCE":
            self.access_level = "admin"
            return True
        return False
