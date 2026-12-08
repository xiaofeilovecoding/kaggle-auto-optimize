# VQCC playbook

Use this reference alongside the [general Kaggle workflow](kaggle-playbook.md) when the target is the Google Quantum AI Verifiable Quantum Circuit Compilation competition. Use the current competition metric and verifier releases as the authority. Obtain competition materials through Kaggle and pin the environment used for each recorded result.

## Evidence and candidate selection

- Look up relevant notebook versions, datasets, GitHub commits, releases, code history, and discussion links. Search with task names and mechanism terms such as fixed-point phase approximation, finite-field inverse, ancilla lifetime, reversible pebbling, QROM, shared XOR products, and DF-THC factorization.
- Rank candidates by task cost, correctness evidence, reproducibility, and reuse eligibility. Record raw measurements and source versions before choosing a baseline. Tag evidence as public leaderboard, author report, local official full verification, local screen, or estimate. Date every ranking snapshot.
- Reproducing a complete submission requires tracing each of its three inputs. Ask whether the commands regenerate circuits from the described design, patch compiled circuits, only refit numerical factors, or repackage unchanged binaries. Pin numerical inputs, compiler, RNG settings, and relevant dependencies. Record method and hash separately. Preserve source notices. Verify the current rules and sponsor guidance for reuse and documentation.

Official entry points. [Competition and scoring](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation) · [Rules](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/rules) · [Data and verifiers](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation/data) · [Qualtran](https://github.com/quantumlib/Qualtran)

## Select a test by task

When switching the baseline, compare all three component costs on the same protocol. For a one-task experiment, keep the other two tasks' members byte-identical. Run all three full official checks on the exact final ZIP before treating it as submission-ready.

| Task | Investigate | First meaningful test and promotion evidence |
| --- | --- | --- |
| `invsqrt` | Fixed-point approximation, address logic, phase precision, uncomputation, scratch lifetimes | Check segment boundaries and worst-case phase margin over the required input domain. Test measurement branches, phase, and restored registers. Confirm full official cost. |
| `dqi` | Finite-field basis and inverses, zero and exceptional cases, scratch lifetimes, measurement-based cleanup | Quantify peak-width intervals and expected Toffoli and repetition costs. Run a fixed common input panel with edge cases and phase checks, then run the official verifier with multiple prespecified salts. Record shots, value and phase failures, width and mean executed Toffolis. |
| `dfthcsos` | Factorization, QROM address grouping, shared products, angle loading, channel count and cutpoints | Check loaded words, phase and inverse behavior. Verify energy gap, one- and two-body errors, effective norm and resource totals before accepting a lower cost. Test the exact factorization with its loaders. |

When official DQI sampling combines the circuit hash with a salt, identical salts across two circuits can generate different samples. Use controlled input panels for causal comparison and run the official verifier unchanged for full evidence. If the expected improvement is similar to the salt-to-salt swing, retain the incumbent until the outcome is stable across panels.

A VQCC archive contains one `invsqrt.kmb` or `invsqrt.kmx`, one `dqi.kmb` or `dqi.kmx`, and `dfthcsos/submission.npz` alongside consecutively numbered `angle_k_N.kmb` or `.kmx` files starting at zero. Check contents and order-independent per-file hashes as well as the final archive digest. Track each task's official cost (lower is better) and the leaderboard-style geometric mean of reference-cost ratios (higher is better). With the same task references, the relative change implied by an isolated task is `(baseline_cost / candidate_cost) ** (1/3)`. Label the computed value as a local estimate or ratio unless a Kaggle submission receipt provides the score.

## Optional receipt comparison

`scripts/compare_vqcc.py` consumes two submission ZIPs and two full local verifier receipts. It checks archive SHA-256, expected ZIP layout, byte identity for the other tasks, successful task results, and a shared salt. It prints the cost change for that pair and the implied relative total score. Run it for each independent salt. Check verifier revision, inputs, settings and robustness in the experiment record.

```bash
python /path/to/kaggle-auto-optimize/scripts/compare_vqcc.py dqi \
  baseline.zip baseline.json candidate.zip candidate.json
```

Receipt schema supported by the helper (replace the values with actual verifier output):

```json
{
  "archive_sha256": "<SHA-256 of the submission ZIP>",
  "mode": "full",
  "salt": "validation-a",
  "results": {
    "dqi": {
      "return_code": 0,
      "verifier": { "status": "PASS", "score": 100000 }
    }
  }
}
```

Use the `results` entry for the selected task. The helper accepts the existing `verify_candidate.py` receipt shape. In a different workspace, wrap the official verifier and produce the same envelope from the actual outcome and ZIP digest. Keep the original verifier values and logs. The helper compares receipts offline and reads ZIP members in streaming chunks.
