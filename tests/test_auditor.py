import unittest
from auditor import parse_sitemap_urls, audit_html_meta
class TestSeoAuditor(unittest.TestCase):
    def test_sitemap_and_meta(self):
        urls = parse_sitemap_urls('<urlset><url><loc>https://ex.com/</loc></url></urlset>')
        self.assertEqual(urls, ['https://ex.com/'])
        rep = audit_html_meta('<title>Loja Demo</title><meta name="description" content="Teste"><h1>Oi</h1>')
        self.assertTrue(rep['seo_healthy'])
