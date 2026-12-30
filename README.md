# How StarScale keeps each Etsy shop separate

**Does StarScale mix two shops?** No. In the tests below, against stand-ins, no request of one shop used another shop's
proxy, token, cookies or pictures, and none named the seller's StarScale account.

StarScale is a tool for Etsy sellers, built on commercial API access approved by Etsy. Its code is private. This
repository says what is checked, how often, and what came out. **These results are published by StarScale about its own
software. They are not an independent audit.**

## What is checked

<!-- latest -->
| Claim | What we try | What would count as a failure | Latest result |
|---|---|---|---|
| A shop with a proxy goes out through that proxy only | Ask for any other destination | Any other destination is reached | passed (2026-12-30) |
| Nothing kept for one shop reaches another | Serve shops one after the other and at once | A connection, cookie or cache crosses | passed (2026-12-30) |
| A request names no account of yours | Read everything the stand-in Etsy receives | Your account appears, or a new field | passed (2026-12-30) |
| Each shop uses its own token | Renew many tokens at once | A token of another shop, or a stale one | passed (2026-12-30) |
| A proxy found changed or down stops the request | Change its address, cut it | A request is served anyway | passed (2026-12-30) |
| Pictures leave without hidden metadata | Send pictures of many formats | Metadata or a file name is left, or a pixel changes | passed (2026-12-30) |
| One proxy and one address belong to one shop | Give them to a second shop | The second shop gets them | passed (2026-12-30) |

Full result: [results/2026-12-30-6.md](results/2026-12-30-6.md)
<!-- /latest -->

Every scenario is described in [TESTS.md](TESTS.md), with the deliberate break that its tests have to notice.
Each run adds a file to [results](results/), failures included, and earlier files are not rewritten. A few checks are not
described here: results only say whether they passed.

The tests run against stand-ins for Etsy, the proxies and the database. No request reaches Etsy. The first result was run
by hand on a development computer with 50 shops and 10,000 requests. A nightly run with 200 shops and 100,000 requests
is prepared but has not run yet.

The first three runs with 200 shops and 100,000 requests, on 2026-12-30, failed and are kept in
[results](results/). The test itself was at fault: the computer ran out of outgoing ports, the run asked for more than the
daily Etsy quota that StarScale enforces, and the test process crashed while closing. The test was changed, not StarScale.
In those three runs, no request crossed from one shop to another.

## The path of a request

![One server, one lane per shop. A shop with a proxy reaches Etsy through its own address. Shops without a proxy share the server's address. All use one application.](diagram.webp)

- Shop A: its own token, then its own proxy, then Etsy.
- Shop B: its own token, then another proxy, then Etsy.
- Shop C, without a proxy: its own token, then the server's address, shared with every shop without a proxy.
- Common to all: the StarScale application and the software.

## In production

<https://starscale.app/isolation.json> gives a counter of the address checks made on real shops with a proxy: since when,
more than how many, and how many found a wrong address. When a check finds a wrong address, nothing more is sent for that
shop until its proxy is tested again. The counter is published by StarScale and names no shop.

## Limits

- Every shop uses one StarScale application, like the customers of any tool, and Etsy knows which shops authorised it.
- Without a proxy, shops share the server's address, including shops of other customers.
- Proxy addresses are checked periodically: a change between two checks can go unnoticed until the next one.
- A test against stand-ins shows what the software sends. It says nothing about a real proxy.
- What you publish or show Etsy yourself is outside StarScale.
- StarScale does not decide what Etsy does.

## Example

[example](example/) is a small model of the principle, written for this repository. It is a simplified example of the
principle. It is not StarScale's production code, which is private.

## Licence

© 2026 StarScale, Zibrian Cadinot. See [LICENSE](LICENSE).

More: <https://starscale.app/docs/shops/isolation-proof>
