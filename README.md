# green-rabbit-enhance

Holds a random nonce in `nonce.txt` (16 bytes, lowercase hex).

```sh
python3 nonce.py check    # validate nonce.txt (exit 1 if malformed)
python3 nonce.py rotate   # replace it with a fresh nonce
python3 -m unittest discover tests
```
