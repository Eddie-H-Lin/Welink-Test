"""批量生成 WeLink 扫码聊天二维码。

用法:
    pip install "qrcode[pil]"
    python make_qr.py https://your-domain/welink-chat/index.html l00123456:张三 w00654321:李四

每个员工输出一张 PNG：qr_<uid>.png
"""
import sys
from urllib.parse import urlencode

import qrcode


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    base_url = sys.argv[1]
    for item in sys.argv[2:]:
        uid, _, name = item.partition(":")
        query = {"uid": uid}
        if name:
            query["name"] = name
        url = f"{base_url}?{urlencode(query)}"

        img = qrcode.make(url, box_size=10, border=2)
        out = f"qr_{uid}.png"
        img.save(out)
        print(f"{out}  ->  {url}")


if __name__ == "__main__":
    main()
