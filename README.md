# Dasoma Build Club: your build repository

You run every club build in this repository. Keep it **public**: the club checks your runs here, and your proof profile links to them.

## Build Zero (about 15 minutes, no code)

1. Open the **Actions** tab and choose **dasoma-verify**.
2. Click **Run workflow**. Set `build_slug` to `build-zero` and `track` to `public`.
3. When the run turns green, copy its URL from the address bar.
4. Paste it into the club. Ten checks run, and if all pass you earn your first **L1 · CI-attested** stamp.

## Every later build

1. Copy the brief's `dasoma/builds/<slug>.json` into this repository.
2. Use the brief's Claude Code prompt to add the build's measurement to `measure.py`.
3. Run **dasoma-verify** with the build's slug, then submit the run.

## Please don't edit

- **`.github/workflows/dasoma-verify.yml`:** the club checks its hash. Any change, even whitespace, means the run can't be verified.
- **`dasoma/club/`:** the workflow checks these scripts' hashes before running them.
- **The dataset:** it's checked before and after your code runs.

## What a verified level proves

**L1** proves the club's pinned workflow ran on the pinned public dataset in your repository and produced these numbers. It does not prove you wrote or understood the code; that's what L2 replication by other members is for.

**L3** means you ran the build on your own data. **Never commit private data to this public repository.** For private data, run `measure.py` locally and submit RESULTS.json as an own-data self-report. Only use the own-data track in CI with data you're allowed to publish. The club uses only the numbers you choose to share, and only in aggregate.
