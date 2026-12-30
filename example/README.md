# Example: one shop, one proxy, one token

This is a simplified example of the principle. It is not StarScale's production code, which is private.

It starts a pretend Etsy and two pretend proxies on your computer, gives two invented shops one proxy and one token each,
sends their requests and counts the crossings. It needs Python only, and contacts nothing outside your computer.

```bash
python two_shops.py
```

Now break it, in two ways: both shops share one proxy, or the shops use each other's token. Both runs have to fail.

```bash
python two_shops.py --share-one-proxy
```

```bash
python two_shops.py --swap-tokens
```

Its results say nothing about StarScale and are never mixed with the results in [results](../results/).
