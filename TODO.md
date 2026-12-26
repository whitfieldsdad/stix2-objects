# TODO

## Add regression tests

Rebuild the graphs from the real bundles, and compare them with known-good answers, so that a code change can't silently drop or change links. The current tests only check individual functions, using small made-up examples.

- [ ] Learn more about regression testing, and decide whether this is the right approach
- [ ] **Totals:** check the number of nodes and edges of each type in each dataset (e.g. MITRE CAPEC has 271 links to MITRE ATT&CK)
- [ ] **Specific links:** check a few links by hand (e.g. `CAPEC-648` to `T1113`), since links can point to the wrong object without changing the totals
- [ ] **Rules:** check things that should always be true (e.g. only `revoked-by` links involve revoked techniques)
- [ ] Add a command that updates the expected totals when new versions of the datasets are released

Start with the latest version of each dataset, and two or three historical versions, so that the tests are quick enough to run after every change.
