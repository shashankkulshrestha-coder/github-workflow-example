What happens when a job fails
Default behavior

If a step fails, the remaining steps in that job are skipped. Only steps with if: always() or if: failure() still run.
Jobs that needs the failed job are skipped.
Independent jobs keep running.
The workflow run is marked failed.

Status functions:

success() is the default. It is true if all previous steps or jobs succeeded.
failure() is true if any previous step or needed job failed.
always() runs regardless of status, including cancellation.
cancelled() is true if the run was cancelled.
Other controls:

continue-on-error: true can also be set at job level, for example for experimental matrix entries.
timeout-minutes stops hung jobs.
needs.<job>.result can be success, failure, cancelled or skipped.
fail-fast defaults to true. When one matrix job fails, GitHub cancels the others still in progress.

```
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false            # don't cancel other matrix jobs when one fails
      matrix:
        node: [18, 20, 22]
    steps:
      - uses: actions/checkout@v4
      - run: npm test
      - run: ./optional-lint.sh
        continue-on-error: true   # step failure doesn't fail the job
      - if: failure()
        run: echo "Tests failed, collecting logs"
      - if: always()
        uses: actions/upload-artifact@v4
        with: { name: logs-${{ matrix.node }}, path: logs/ }

  notify:
    needs: test
    if: always()                  # run even if test failed or was skipped
    runs-on: ubuntu-latest
    steps:
      - run: echo "Test result: ${{ needs.test.result }}"

  rollback:
    needs: test
    if: failure()                 # only when a needed job failed
    runs-on: ubuntu-latest
    steps:
      - run: ./rollback.sh

  deploy:
    needs: test                   # default: skipped if test fails
    runs-on: ubuntu-latest
    steps:
      - run: ./deploy.sh
```
