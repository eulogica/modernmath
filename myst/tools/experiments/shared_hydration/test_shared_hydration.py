"""Synthetic unit tests and optional JS runtime reconstruction test."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from shared_hydration import MARKER, experiment, js_string, parse_page


def fixture(stream):
    return ('<!doctype html><head><!-- light_pages.py --></head><body><p>unchanged text</p>'
            '<script>'+MARKER+js_string(stream)+');</script><div>after</div></body>')


class SharedHydrationTest(unittest.TestCase):
    def test_roundtrip(self):
        shared = ['apostrophe\' and "quotes"', '</script> <!--', 'β math \\alpha', {'_7':8}]
        streams = [json.dumps([i, *shared, -i], ensure_ascii=False, separators=(',',':'))+'\n'
                   for i in [3,4,5]]
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            paths = [root/f'{i}.html' for i in range(len(streams))]
            for path, stream in zip(paths, streams):
                path.write_bytes(fixture(stream).encode())
                self.assertEqual(parse_page(path)['stream'], stream)
            result = experiment(paths,root/'out')
            self.assertEqual(result['span'],[1,5])
            self.assertEqual(result['elements'],4)
            out = root/'out'
            asset = (out/result['asset']).read_text()
            self.assertNotIn('</script>',asset)
            self.assertTrue(result['asset_url'].startswith('/__mm_experiment__/shared-'))
            for path in paths:
                self.assertIn('src="'+result['asset_url']+'"', (out/path.name).read_text())
            for row, path, stream in zip(result['rows'], paths, streams):
                self.assertEqual(row['stream_sha256'],hashlib.sha256(stream.encode()).hexdigest())
                self.assertIn('<p>unchanged text</p>',(out/path.name).read_text())
                self.assertIn('<div>after</div>',(out/path.name).read_text())
            if shutil.which('node'):
                for path, stream in zip(paths,streams):
                    html=(out/path.name).read_text()
                    call=html.split('<script>'+MARKER)[1].split('</script>')[0]
                    program='const window={__reactRouterContext:{streamController:{enqueue(s){process.stdout.write(s)}}}};\n'+asset+MARKER+call
                    got=subprocess.check_output(['node','-'],input=program.encode()).decode()
                    self.assertEqual(got,stream)

    def test_refuses_unrecognized_source(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'not-supported.html'
            p.write_text('<html><script>doSomething()</script></html>')
            with self.assertRaises(ValueError):
                parse_page(p)

if __name__ == '__main__':
    unittest.main()
