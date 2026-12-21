# webhook-consumer-starter

Record verified webhook deliveries once in a SQLite inbox.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Open a SQLite connection and call `receive(db, "evt-7", "order.created")` after verifying the provider signature on the original bytes. The first call returns 202, the same event returns 200, and a conflicting type returns 409.

## Limitations

Only the inbox is implemented. Require upstream verification and a dedicated connection. Scope the database per trusted sender. A durable worker must process queued records and track completion separately.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
