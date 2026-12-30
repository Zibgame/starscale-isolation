# Test catalogue

Each family below lists its scenarios, what counts as a failure, and the protection that is broken on purpose to show
that the tests notice. A family whose break goes unnoticed counts as failed.

## Network exit

What is tried: connections to addresses a shop should not reach. What is counted: connections accepted.

- Reach a public address while no shop is being served.
- Use a shop with a proxy to reach another address, another port, or Etsy directly.
- Use a shop's way out after its request has ended.
- Reach a public IPv6 address, in every mode.
- Ask for a destination by name.
- Ask for a name that hides one public address among local ones.
- Ask for a name that does not exist.
- Keep the local network open for the database.
- Open a real connection to a forbidden address.
- Serve eight shops at the same moment and try each other's way out.

Broken on purpose: a shop may use another shop's proxy. A destination asked by name is not checked.

## One client per shop

What is tried: serving shops one after the other and at once. What is counted: anything kept from one shop that reaches another.

- Each shop leaves by its own proxy with its own token.
- A cookie does not outlive its request.
- The computer's own proxy settings are ignored.
- Two shops never share a connection.
- A redirect stays on the shop's proxy and loses the token.
- Work done side by side stays with its shop.
- Stored copies and locks are per shop.
- Outside a request, no shop is selected.

Broken on purpose: the computer's proxy settings are used. A stored copy is shared by all shops.

## Fields sent

What is tried: every kind of request, for eight shops of two accounts. What is counted: everything the stand-in Etsy receives.

- Only an expected list of headers is sent. A new one fails the test.
- The name and the application key are the same for every shop.
- No account or shop identifier of StarScale appears anywhere.
- A token renewal sends three fields.
- A picture keeps neither its name nor its metadata.
- A shop's requests name only that shop.
- A cookie is only ever the shop's own.
- A public reading carries no shop token.

Broken on purpose: the account is added to a request.

## Authorisation link

- The link carries an expected list of fields and nothing more.
- Neither the account nor the shop is in it.
- Its one-time value is new every time and shares no common part.

Broken on purpose: the one-time value is made from known information.

## Exit address

What is tried: proxies that change, fail or answer nonsense. What is counted: requests served when they should not be.

- A proxy changes address.
- A proxy takes another shop's address.
- An address is recorded for nobody, or for another shop.
- A stopped shop stays stopped.
- It serves again once its proxy is tested again.
- The answer to a check cannot be read.
- The proxy is down.
- The proxy was never tested.
- Checks are repeated periodically, shop by shop.
- A check still works when one of its sources is down.

Broken on purpose: a changed address is accepted.

## Proxy address

- Private, local and reserved addresses are refused.
- StarScale's own server is refused.
- IPv6 is refused.
- A name that cannot be resolved sends nothing.
- The address that was checked is the one used.
- A hostile login cannot change the destination.

Broken on purpose: a private address is accepted.

## Token renewal

- Many requests of one shop need a new token at once, and all succeed.
- Several shops renew at once and never receive each other's token.
- A refused renewal sends nothing else.

Broken on purpose: an old token is used again.

## Failures, logs and errors

- A proxy is cut, then restored: the request fails, no other way is taken, service resumes.
- A missing proxy sends nothing.
- An error from Etsy stays with its shop.
- No token or password is written in a log or an error message.

Broken on purpose: a proxy that is down is bypassed. A token is written in a log.

## Pictures

- Fourteen kinds of pictures lose their hidden metadata and keep their pixels.
- The direction of a turned photo and the colour profile stay.
- Whatever is added after the picture is cut off.
- A file that cannot be read is not sent.

Broken on purpose: the original picture is sent.

## Database rules

- A shop holds the address its proxy was tested with.
- No second shop gets that address, in the same account or another.
- One proxy serves one shop.
- Two accounts cannot save the same proxy.
- A proxy cannot move to a held address.
- The application cannot read or change who holds an address.
- The public counter never gives the number of checks.

Broken on purpose: one address is given to two shops.

## Load

What is sent: many requests for many invented shops, several at a time, with token renewals, picture uploads, errors, cut
proxies and proxies that change address. What is counted, all expected to be zero:

- requests through another shop's proxy;
- tokens, cookies or pictures of another shop;
- wrong proxy logins;
- requests naming the seller's account;
- pictures with metadata or their file name;
- requests served with a cut proxy or after an address change;
- failures for a healthy shop.

Broken on purpose: the proxies of two shops are swapped. The counters must not be zero.
