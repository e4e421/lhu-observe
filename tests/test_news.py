import unittest
from scripts.update_news import parse_feed

class FeedTests(unittest.TestCase):
    def test_relevance_urls_and_flag(self):
        xml = b'''<rss><channel><item><title>\xe9\xbe\x8d\xe8\x8f\xaf\xe7\xa7\x91\xe5\xa4\xa7\xe4\xba\x8b\xe6\x95\x85</title><link>https://example.org/a</link><source>Test</source><pubDate>Fri, 18 Dec 2026 00:00:00 GMT</pubDate></item><item><title>Other</title><link>https://example.org/b</link></item><item><title>\xe9\xbe\x8d\xe8\x8f\xaf\xe7\xa7\x91\xe5\xa4\xa7</title><link>javascript:alert(1)</link></item></channel></rss>'''
        result = parse_feed(xml)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['flag'], '待人工確認')
        self.assertEqual(result[0]['source'], 'Test')
        self.assertIn('事故', result[0]['matched_terms'])

if __name__ == '__main__': unittest.main()
