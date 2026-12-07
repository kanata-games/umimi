#!/usr/bin/env python3
"""claude.ai のアーティファクト用 index.html を作る。
前の公開ツールが 自動で付けていた外枠（doctype・viewport・[hidden] のルール）を そのまま付ける。
  python3 source/build_artifact.py dev  /tmp/out   … 開発版（title を「ウミミの箱庭 開発版」に）
  python3 source/build_artifact.py prod /tmp/out   … 本番
できた index.html だけを publish_files（patch・slug と base_version つき）で 公開する。画像は 変えたものだけ 足す。
"""
import pathlib, sys
here = pathlib.Path(__file__).resolve().parent
PRE = '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n'
POST = '\n</body></html>'
def main():
    kind, out = sys.argv[1], pathlib.Path(sys.argv[2]); assert kind in ('dev','prod')
    game = (here/'game.html').read_text(encoding='utf-8')
    if kind == 'dev':
        assert game.count('<title>ウミミの箱庭</title>') == 1
        game = game.replace('<title>ウミミの箱庭</title>', '<title>ウミミの箱庭 開発版</title>')
    out.mkdir(parents=True, exist_ok=True)
    (out/'index.html').write_bytes((PRE + game + POST).encode('utf-8'))
    print(out/'index.html', (out/'index.html').stat().st_size)
if __name__ == '__main__':
    main()
