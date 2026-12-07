import mcp.client.auth.oauth2 as mcp_oauth2

from mcp.client.auth.utils import issuers_match
from mcp.client.auth.exceptions import OAuthFlowError

from key_value.aio.stores.disk import DiskStore
from key_value.aio.wrappers.encryption import FernetEncryptionWrapper
from cryptography.fernet import Fernet

from pathlib import Path
from contextlib import asynccontextmanager

from langchain.mcp import MCPAdapter
from fastmcp import Client
from fastmcp.client.auth import OAuth

from src.config.settings import (
    GMAIL_CLIENT_ID,
    GMAIL_CLIENT_SECRET,
    OAUTH_STORAGE_ENCRYPTION_KEY
)

# Temporary compatibility fix for Google's OAuth issuer
def validate_metadata_issuer_compat(oauth_metadata, expected_issuer):

    actual_issuer = str(oauth_metadata.issuer)

    if not issuers_match(actual_issuer, expected_issuer):
        raise OAuthFlowError(
            f"Authorization server metadata issuer mismatch: "
            f"{actual_issuer} != {expected_issuer}"
        )


# Replace the SDK's strict validator at runtime
mcp_oauth2.validate_metadata_issuer = validate_metadata_issuer_compat

# --------------------------------
# 1. Local MCP server configuration
# --------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SERVER_PATH = (
    PROJECT_ROOT
    / "mcp_servers"
    / "local_filesystem"
    / "server.py"
)


# --------------------------------
# 2. Local MCP connection
# --------------------------------

@asynccontextmanager
async def get_mcp_tools():

    async with MCPAdapter(SERVER_PATH) as adapter:

        tools = await adapter.list_tools()

        yield tools


# --------------------------------
# 3. Gmail remote MCP configuration
# --------------------------------

GMAIL_MCP_URL = "https://gmailmcp.googleapis.com/mcp/v1"

GMAIL_SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]

# Persistent encrypted OAuth token storage
token_store = DiskStore(
    directory=PROJECT_ROOT / ".oauth_tokens"
)

encrypted_token_store = FernetEncryptionWrapper(
    key_value=token_store,
    fernet=Fernet(OAUTH_STORAGE_ENCRYPTION_KEY.encode())
)

# --------------------------------
# 4. Gmail remote MCP connection
# --------------------------------

@asynccontextmanager
async def get_gmail_mcp_tools():

    # Create OAuth configuration
    oauth = OAuth(
        mcp_url=GMAIL_MCP_URL,
        client_id=GMAIL_CLIENT_ID,
        client_secret=GMAIL_CLIENT_SECRET,
        scopes=GMAIL_SCOPES,
        client_name="Enterprise AI Assistant",
        token_storage=encrypted_token_store,
    )

    # Create remote MCP client
    gmail_client = Client(
        GMAIL_MCP_URL,
        auth=oauth
    )

    # Connect to Gmail MCP server
    async with MCPAdapter(gmail_client) as adapter:

        tools = await adapter.list_tools()

        yield tools

# --------------------------------
# 5. Remote Knowledge MCP configuration
# --------------------------------

REMOTE_KNOWLEDGE_MCP_URL = (
    "https://numerous-olive-tick.fastmcp.app/mcp"
)


# --------------------------------
# 6. Remote Knowledge MCP connection
# --------------------------------

@asynccontextmanager
async def get_remote_knowledge_mcp_tools():

    # Create remote MCP client with OAuth
    knowledge_client = Client(
        REMOTE_KNOWLEDGE_MCP_URL,
        auth="oauth"
    )

    # Connect to Remote Knowledge MCP server
    async with MCPAdapter(knowledge_client) as adapter:

        tools = await adapter.list_tools()

        yield tools