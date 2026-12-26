# M04 bounded reproduction status

- PDK: `/home/manmathesh/ihp_workspace/IHP-Open-PDK/ihp-sg13g2`, revision `e8fba183eb8f40bbbb7319eecab7d68d040da51d`, matching the historical setup record. Local PDK working-tree edits/untracked setup files were observed and left untouched.
- C++ `twin` and SystemC-AMS `ate` targets rebuilt successfully with `cmake --build build --target twin ate -j2`.
- Existing WP04 regression target: PASS, grid symmetry 1.24742e-10; 14 tests passed.
- Existing WP05 regression target: PASS, 13 tests passed.
- Existing WP06 adaptive-search regression: PASS, 18 tests passed.
- Diagnosis engine unit/replay tests: PASS, 5 tests passed.
- These are builds and regressions against archived/configured inputs; no representative fresh PDK transient, fresh extraction, or full campaign reproduction is claimed.
- Exact logs are in `audit/execution_logs/`. Licensing and ownership clearance remains separate and unresolved.
