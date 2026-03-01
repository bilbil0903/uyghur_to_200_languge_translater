#!/usr/bin/env python3
"""
NLLB-200 翻译脚本 - 支持7种语言互译
使用示例:
  python3 translate.py -s eng_Latn -t zho_Hans "Hello world"
  python3 translate.py -s zho_Hans -t uig_Arab "你好"
"""

from transformers import pipeline
import argparse

# 支持的语言代码
LANG_CODES = {
    'zho_Hans': '简体中文',
    'zho_Hant': '繁体中文',
    'eng_Latn': '英语',
    'jpn_Jpan': '日语',
    'kor_Hang': '韩语',
    'uig_Arab': '维吾尔语',
    'tur_Latn': '土耳其语',
}

translator_cache = {}


def get_translator(src, tgt):
    key = (src, tgt)
    if key not in translator_cache:
        translator_cache[key] = pipeline('translation', model='facebook/nllb-200-distilled-600M', src_lang=src, tgt_lang=tgt)
    return translator_cache[key]


def translate(text, src, tgt):
    t = get_translator(src, tgt)
    return t(text)[0]['translation_text']


def main():
    p = argparse.ArgumentParser(description='NLLB 翻译工具 (7种语言)')
    p.add_argument('-s', '--src', default='eng_Latn', help='源语言')
    p.add_argument('-t', '--tgt', default='zho_Hans', help='目标语言')
    p.add_argument('text', nargs='?', help='要翻译的文本')
    p.add_argument('-l', '--list', action='store_true', help='列出语言代码')
    args = p.parse_args()

    if args.list:
        for c, n in LANG_CODES.items():
            print(f'{c}: {n}')
        return

    if not args.text:
        args.text = input('请输入文本: ')

    result = translate(args.text, args.src, args.tgt)
    print(result)


if __name__ == '__main__':
    main()
