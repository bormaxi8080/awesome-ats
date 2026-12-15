# Directory data

The migration ledger records all distinct external destinations by section at commit `62613f0`. A product, its jobs portal and the documentation explaining the portal can have three different URLs. The first two can be resources. Supporting evidence is a reference.

Keep the ledger as a historical fixture. Document an intentional retirement or move before adjusting the migration test. Never refresh the fixture just to make a test pass. Reproduce the URL inventory with `python tools/inventory.py`.

The schema reserves stable resource identifiers for links between products. An empty list means the metadata is unknown or unassigned. An unknown market does not imply worldwide availability. Review dates describe an explicit editorial check with a limited scope.
