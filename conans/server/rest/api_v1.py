from bottle import Bottle
from conans.server.rest.bottle_plugins.non_ssl_blocker import NonSSLBlocker
from conans.server.rest.bottle_plugins.http_basic_authentication import HttpBasicAuthentication
from conans.server.rest.bottle_plugins.jwt_authentication import JWTAuthentication
from conans.server.rest.bottle_plugins.return_handler import ReturnHandlerPlugin
from conans.errors import EXCEPTION_CODE_MAPPING
from conans.server.rest.controllers.conan_controller import ConanController
from conans.server.rest.controllers.users_controller import UsersController
from conans.server.rest.controllers.file_upload_download_controller import FileUploadDownloadController
from conans.server.rest.bottle_plugins.version_checker import VersionCheckerPlugin


class ApiV1(Bottle):

    def __init__(self, credentials_manager, updown_auth_manager,
                 ssl_enabled, server_version, min_client_compatible_version,
                 *argc, **argv):

        self.credentials_manager = credentials_manager
        self.updown_auth_manager = updown_auth_manager
        self.ssl_enabled = ssl_enabled
        self.server_version = server_version
        self.min_client_compatible_version = min_client_compatible_version
        Bottle.__init__(self, *argc, **argv)

    def setup(self):
        self.install_plugins()
        # Install conans controller
        ConanController("/conans").attach_to(self)
        # Install users controller
        UsersController("/users").attach_to(self)
        # Install updown controller
        if self.updown_auth_manager:
            FileUploadDownloadController("/files").attach_to(self)

    def install_plugins(self):
        """TODO: Implement this function"""
        # Install SSL blocker if SSL is enabled
        if self.ssl_enabled:
            self.install(NonSSLBlocker())
    
        # Install version checker
        self.install(VersionCheckerPlugin(self.server_version, self.min_client_compatible_version))
    
        # Install authentication plugins
        if self.credentials_manager:
            self.install(HttpBasicAuthentication(self.credentials_manager))
            self.install(JWTAuthentication(self.credentials_manager))
    
        # Install return handler (should be last to handle responses)
        self.install(ReturnHandlerPlugin())
