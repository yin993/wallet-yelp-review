import os
import tempfile

# One-line Yelp review by a wallet of its owner's spending, under the
# 199-character gate. Deliberately avoids the saturated lanes (2 a.m.
# impulse buys, unused gym subscription, round-up savings); drafts
# considered included expired gift cards and a jacket bought for its
# pockets. The kayak paddle with no kayak is specific wallet's-eye
# evidence: the wallet holds the receipt.
LINE = "★☆☆☆☆ Every Friday he promises 'just essentials,' then I wake up holding a receipt for a kayak paddle. We live in a studio. With no kayak."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(LINE.encode("utf-8"))
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
