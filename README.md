# Awesome MariaDB

Make imported totals stable under repeated upserts.

## Decision

Use a unique SKU and compare ON DUPLICATE KEY UPDATE units=VALUES(units) with adding the incoming units. Replacing the level works for authoritative snapshots. An increment works for deltas only when you can identify events already processed.

## Reading path

1. [Choose insert syntax](https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/inserting-loading-data/insert)
2. [Compare duplicate-key behavior](https://mariadb.com/docs/server/reference/sql-statements/data-manipulation/inserting-loading-data/insert-on-duplicate-key-update)
3. [Check the server version and implementation](https://github.com/MariaDB/server)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def levels(rows):
    result = {}
    for sku, count in rows:
        if type(count) is not int or count < 0:
            raise ValueError("invalid units")
        result[sku] = count
    return result

assert levels([("A",3)] * 2) == {"A":3}
assert levels([("A",3),("A",0)]) == {"A":0}
assert levels([]) == {}
```

## Limitations

Assumes one unique key and ordered snapshots. Add a version guard if older batches can arrive later. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
