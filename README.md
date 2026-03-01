# facebook/nllb-200-distilled-600M Python  Demo

支持200种语言互译的轻量级翻译工具。

## 支持语言

| 代码 | 语言 |
|------|------|
| zho_Hans | 简体中文 |
| zho_Hant | 繁体中文 |
| eng_Latn | 英语 |
| jpn_Jpan | 日语 |
| kor_Hang | 韩语 |
| uig_Arab | 维吾尔语 |
| tur_Latn | 土耳其语 |

## 使用方法

```bash
# 英译中
python3 translate.py -s eng_Latn -t zho_Hans "Hello world"

# 中译日
python3 translate.py -s zho_Hans -t jpn_Jpan "你好"

# 中译维
python3 translate.py -s zho_Hans -t uig_Arab "你好"

# 交互输入
python3 translate.py -s eng_Latn -t zho_Hans

# 查看语言代码
python3 translate.py -l
```

## 参数说明

- `-s, --src`: 源语言代码（默认: eng_Latn）
- `-t, --tgt`: 目标语言代码（默认: zho_Hans）
- `-l, --list`: 列出支持的语言代码
- `text`: 要翻译的文本（可选，未提供时进入交互模式）

## 模型信息

- **模型**: `facebook/nllb-200-distilled-600M`
- **参数量**: 6亿
- **框架**: Hugging Face Transformers
- **模型支持**: 200种语言

## 依赖

```bash
pip install transformers
```
