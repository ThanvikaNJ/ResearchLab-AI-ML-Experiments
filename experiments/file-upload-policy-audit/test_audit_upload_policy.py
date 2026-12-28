import unittest
from audit_upload_policy import audit

class UploadAuditTests(unittest.TestCase):
    def test_safe_record_has_no_findings(self):
        record={"filename":"photo.png","declared_mime":"image/png","detected_mime":"image/png","size_bytes":100,"max_size_bytes":1000,"storage_outside_webroot":True,"publicly_executable":False}
        self.assertEqual(audit(record),[])
    def test_script_extension_is_flagged(self):
        self.assertIn("UPLOAD-002",[x["id"] for x in audit({"filename":"x.php"})])
    def test_path_like_filename_is_flagged(self):
        self.assertIn("UPLOAD-001",[x["id"] for x in audit({"filename":"../x.png"})])
    def test_public_execution_is_critical(self):
        result=audit({"filename":"x.bin","publicly_executable":True})
        self.assertIn({"severity":"CRITICAL","id":"UPLOAD-006","finding":"Uploaded content is publicly executable"},result)
    def test_mime_mismatch_is_flagged(self):
        result=audit({"filename":"x.jpg","declared_mime":"image/jpeg","detected_mime":"text/plain"})
        self.assertIn("UPLOAD-003",[x["id"] for x in result])
if __name__=="__main__": unittest.main()
