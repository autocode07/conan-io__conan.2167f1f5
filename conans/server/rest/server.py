import bottle
from conans.server.rest.api_v1 import ApiV1
from conans.model.version import Version


class ConanServer(object):
    """
        Server class. Instances api_v1 application and run it.
        Receives the store.

    """
    store = None
    root_app = None

    def __init__(self, run_port, ssl_enabled, credentials_manager,
        updown_auth_manager, authorizer, authenticator, file_manager,
        search_manager, server_version, min_client_compatible_version):
        """TODO: Implement this function"""
        self.run_port = run_port
        self.ssl_enabled = ssl_enabled
        self.credentials_manager = credentials_manager
        self.updown_auth_manager = updown_auth_manager
        self.authorizer = authorizer
        self.authenticator = authenticator
        self.file_manager = file_manager
        self.search_manager = search_manager
        self.server_version = server_version
        self.min_client_compatible_version = min_client_compatible_version
    
        # Initialize the root application with API v1
        self.root_app = ApiV1(credentials_manager, updown_auth_manager, 
                             authorizer, authenticator, file_manager,
                             search_manager, server_version, 
                             min_client_compatible_version)

    def run(self, **kwargs):
        port = kwargs.pop("port", self.run_port)
        debug_set = kwargs.pop("debug", False)
        host = kwargs.pop("host", "localhost")
        bottle.Bottle.run(self.root_app, host=host,
                          port=port, debug=debug_set, reloader=False)
