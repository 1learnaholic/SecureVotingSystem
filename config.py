# Name of the SQLite file that holds students, token hashes and encrypted votes.
# (The tests change this value so they do not touch the real election data.)
DATABASE_FILE = "voting.db"

# File that stores the AES key after it was encrypted with the admin password.
KEY_FILE = "admin_key.json"

# Candidates for class representative: {candidate id: candidate name}.
CANDIDATES = {
    "C1": "Aya",
    "C2": "Rana",
    "C3": "Shahad",
}

# Default number of minutes that the voting stays open.
DEFAULT_VOTING_MINUTES = 5

# Minimum length we accept for the administrator password.
MIN_ADMIN_PASSWORD_LENGTH = 8
