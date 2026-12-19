import tempfile
import unittest
from pathlib import Path
from audit_manifest import audit

FIXTURE = """<manifest xmlns:android="http://schemas.android.com/apk/res/android">
<uses-permission android:name="android.permission.CAMERA"/>
<application android:debuggable="true" android:usesCleartextTraffic="true">
<service android:name=".OpenService" android:exported="true"/>
</application></manifest>"""

class ManifestAuditTests(unittest.TestCase):
    def test_flags_debug_cleartext_permission_and_export(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"AndroidManifest.xml"
            p.write_text(FIXTURE,encoding="utf-8")
            ids={f["id"] for f in audit(p)}
        self.assertTrue({"MANIFEST-002","MANIFEST-003","MANIFEST-004","MANIFEST-005"}.issubset(ids))

    def test_safe_minimal_manifest_has_no_findings(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"AndroidManifest.xml"
            p.write_text('<manifest xmlns:android="http://schemas.android.com/apk/res/android"><application /></manifest>',encoding="utf-8")
            self.assertEqual(audit(p),[])

if __name__ == "__main__":
    unittest.main()
