import os
import calendar
import time
from conans.util.files import md5sum
from conans.paths import PACKAGE_TGZ_NAME, EXPORT_TGZ_NAME


class FileTreeManifest(object):

    def __init__(self, time, file_sums):
        """file_sums is a dict with filepaths and md5's: {filepath/to/file.txt: md5}"""
        self.time = time
        self.file_sums = file_sums

    def __repr__(self):
        ret = "%s" % (self.time)
        for filepath, file_md5 in self.file_sums.items():
            ret += "\n%s: %s" % (filepath, file_md5)
        return ret

    @staticmethod
    def loads(text):
        """ parses a string representation, generated with __repr__ of a
        ConanDigest
        """
        tokens = text.split("\n")
        time = int(tokens[0])
        file_sums = {}
        for md5line in tokens[1:]:
            filename, file_md5 = md5line.split(": ")
            file_sums[filename] = file_md5
        return FileTreeManifest(time, file_sums)

    @classmethod
    @classmethod
    def create(cls, folder):
        """ Walks a folder and create a TreeDigest for it, reading file contents
        from disk, and capturing current time
        """
        current_time = calendar.timegm(time.gmtime())
        file_sums = {}
    
        for root, dirs, files in os.walk(folder):
            for file in files:
                file_path = os.path.join(root, file)
                # Make the path relative to the folder
                relative_path = os.path.relpath(file_path, folder)
                # Normalize path separators to forward slashes
                relative_path = relative_path.replace(os.sep, '/')
                file_sums[relative_path] = md5sum(file_path)
    
        return cls(current_time, file_sums)

    def __eq__(self, other):
        return self.time == other.time and self.file_sums == other.file_sums

    def __ne__(self, other):
        return not self.__eq__(other)
