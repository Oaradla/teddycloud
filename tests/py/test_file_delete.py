#!/usr/bin/env python3
"""
/api/fileDelete on a folder: it goes with everything in it; links are removed, never
followed; the library folder itself is never deleted.

    make test_py TESTS=file_delete
"""

import os
import unittest
from pathlib import Path

from test_hardening import Base, request

SANDBOX = os.environ.get("TC_SANDBOX")
LIBRARY = Path(SANDBOX) / "data" / "library" if SANDBOX else None
DIR = "__delete"


@unittest.skipUnless(SANDBOX, "needs the sandbox from tests/py/with_server.sh")
class FileDelete(Base):
    def setUp(self):
        super().setUp()
        self.folder = LIBRARY / DIR / "album"
        (self.folder / "sub").mkdir(parents=True, exist_ok=True)
        (self.folder / "album.taf").write_bytes(b"x")
        (self.folder / "sub" / "x.txt").write_text("x")
        (self.folder / ".hidden.json").write_text("{}")

    def test_deleting_a_folder_takes_everything_in_it(self):
        outside = LIBRARY.parent / "__keep_me.txt"
        outside.write_text("keep")
        os.symlink(LIBRARY.parent, self.folder / "link")
        try:
            status, text = request("POST", "/api/fileDelete?special=library", f"{DIR}/album")
            self.assertEqual(status, 200, text)
            self.assertFalse(self.folder.exists())
            self.assertTrue(outside.exists(), "a link is removed, never followed")
        finally:
            outside.unlink(missing_ok=True)

    def test_the_library_itself_is_never_deleted(self):
        # (an empty body is never read by the server, nothing is deleted then either)
        for path in ("/", ".", "/./", "x/..", f"{DIR}/.."):
            status, _ = request("POST", "/api/fileDelete?special=library", path)
            self.assertNotEqual(status, 200, repr(path))
            self.assertTrue((self.folder / "album.taf").exists(), repr(path))


if __name__ == "__main__":
    unittest.main()
