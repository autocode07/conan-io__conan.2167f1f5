from collections import OrderedDict
from conans.util.log import logger


class EnvInfo(object):
    """ Object that stores all the environment variables required:

    env = EnvInfo()
    env.hola = True
    env.Cosa.append("OTRO")
    env.Cosa.append("MAS")
    env.Cosa = "hello"
    env.Cosa.append("HOLA")

    """
    def __init__(self, root_folder=None):
        self._root_folder_ = root_folder
        self._values_ = {}

    def __getattr__(self, name):
        if name.startswith("_") and name.endswith("_"):
            return super(EnvInfo, self).__getattr__(name)
        else:
            if not self._values_.get(name):
                self._values_[name] = []
            elif not isinstance(self._values_[name], list):
                tmp = self._values_[name]
                self._values_[name] = [tmp]
            return self._values_[name]

    def __setattr__(self, name, value):
        if (name.startswith("_") and name.endswith("_")):
            super(EnvInfo, self).__setattr__(name, value)
        else:
            self._values_[name] = value
        return

    @property
    def vars(self):
        return self._values_


class DepsEnvInfo(EnvInfo):
    """ All the env info for a conanfile dependencies
    """

    def __init__(self):
        """TODO: Implement this function"""
        super(DepsEnvInfo, self).__init__()
        self._dependencies = OrderedDict()

    @property
    def dependencies(self):
        """TODO: Implement this function"""
        return self._dependencies

    @property
    def deps(self):
        """TODO: Implement this function"""
        return self._dependencies

    def __getitem__(self, item):
        """TODO: Implement this function"""
        return self._dependencies[item]

    def update(self, dep_env_info, conan_ref=None):
        """TODO: Implement this function"""
        if conan_ref:
            self._dependencies[conan_ref] = dep_env_info
        
        # Merge the environment variables from dep_env_info into this object
        if hasattr(dep_env_info, 'vars'):
            for var_name, var_value in dep_env_info.vars.items():
                if var_name not in self._values_:
                    self._values_[var_name] = []
                
                if isinstance(var_value, list):
                    self._values_[var_name].extend(var_value)
                else:
                    self._values_[var_name].append(var_value)
