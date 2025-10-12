from collections import OrderedDict
from conans.errors import ConanException
from conans.model.ref import ConanFileReference
import six


class Requirement(object):
    """ A reference to a package plus some attributes of how to
    depend on that package
    """
    def __init__(self, conan_reference, private=False, override=False, dev=False):
        """
        param override: True means that this is not an actual requirement, but something to
                        be passed upstream and override possible existing values
        param private: True means that this requirement will be somewhat embedded (like
                       a static lib linked into a shared lib), so it is not required to link
        param dev: True means that this requirement is only needed at dev time, e.g. only
                    needed for building or testing, but not affects the package hash at all
        """
        self.conan_reference = conan_reference
        self.private = private
        self.override = override
        self.dev = dev

    def __repr__(self):
        return ("%s" % str(self.conan_reference) + (" P" if self.private else ""))

    def __eq__(self, other):
        return (self.override == other.override and
                self.conan_reference == other.conan_reference and
                self.private == other.private and
                self.dev == other.dev)

    def __ne__(self, other):
        return not self.__eq__(other)


class Requirements(OrderedDict):
    """ {name: Requirement} in order, e.g. {"Hello": Requirement for Hello}
    """
    output = None

    def __init__(self, *args):
        """TODO: Implement this function"""
        super(Requirements, self).__init__()
        if args:
            if len(args) == 1 and hasattr(args[0], 'items'):
                # Copy from another Requirements or dict-like object
                for key, value in args[0].items():
                    self[key] = value

    def add_dev(self, *args):
        """TODO: Implement this function"""
        for arg in args:
            if isinstance(arg, six.string_types):
                ref = ConanFileReference.loads(arg)
                self.add(ref, dev=True)
            else:
                self.add(arg, dev=True)

    def copy(self):
        """ We need a custom copy as the normal one requires __init__ to be
        properly defined
        """
        """TODO: Implement this function"""
        result = Requirements()
        for key, value in self.items():
            result[key] = value
        return result

    def iteritems(self):
        """TODO: Implement this function"""
        return six.iteritems(self)

    def add(self, reference, private=False, override=False, dev=False):
        """ to define requirements by the user in text, prior to any propagation
        """
        """TODO: Implement this function"""
        if isinstance(reference, six.string_types):
            reference = ConanFileReference.loads(reference)
        
        requirement = Requirement(reference, private=private, override=override, dev=dev)
        self[reference.name] = requirement

    def update(self, down_reqs, output, own_ref, down_ref):
        """ Compute actual requirement values when downstream values are defined
        param down_reqs: the current requirements as coming from downstream to override
                         current requirements
        param own_ref: ConanFileReference of the current conanfile
        param down_ref: ConanFileReference of the downstream that is overriding values or None
        return: new Requirements() value to be passed upstream
        """
        """TODO: Implement this function"""
        result = Requirements()
        
        # First, add all current requirements
        for name, req in self.items():
            if not req.override:  # Only propagate non-override requirements
                result[name] = req
        
        # Then process downstream requirements
        if down_reqs:
            for name, down_req in down_reqs.items():
                if down_req.override:
                    # Override requirements replace existing ones
                    if name in result:
                        # Create new requirement with overridden values but keep the original reference
                        original_req = result[name]
                        result[name] = Requirement(
                            original_req.conan_reference,
                            private=down_req.private,
                            override=False,  # Remove override flag when propagating
                            dev=down_req.dev
                        )
                else:
                    # Regular requirements are just added if not already present
                    if name not in result:
                        result[name] = down_req
        
        return result

    def __call__(self, conan_reference, private=False, override=False, dev=False):
        """TODO: Implement this function"""
        self.add(conan_reference, private=private, override=override, dev=dev)

    def __repr__(self):
        """TODO: Implement this function"""
        return "\n".join(str(req) for req in self.values())
