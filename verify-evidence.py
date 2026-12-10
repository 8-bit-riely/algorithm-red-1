#!/usr/bin/env python3
"""Verify the public evidence from a checkout, or the retained owner archive offline."""

import argparse
import base64
from collections import Counter
import csv
from hashlib import sha256
import io
from itertools import combinations
import json
import math
from pathlib import Path
import re
from struct import iter_unpack
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import zlib


ROOT = Path(__file__).resolve().parent
MEASURED = "Algorithm-Red-1-Measured-Evidence-6455.zip"
MEASURED_SHA256 = "6455a7f90a6f3282f100e5298a9176424b9a2237d7364e3c19c6b9a3e5895a58"
AUDIT = "Algorithm-Red-1-Audit-Evidence.zip"
AUDIT_SHA256 = "78d2d69b43a4ec4741f646452b166e7cd71ac5f1b593878652d1ad4fed79fe36"
CAMPAIGNS = {"Sirius30": (30, 600, 11), "Garnet42": (42, 800, 12),
             "Emerald32": (32, 800, 12), "Emerald50": (50, 1200, 12)}
BRANCHES = (1287, 1636)


def check(condition, context):
    if not condition:
        raise ValueError(context)


def digest(data):
    return sha256(data).hexdigest()


def verified_zip(name, expected, prefix=""):
    data = (ROOT / name).read_bytes()
    check(digest(data) == expected, f"{name}: archive SHA-256 differs")
    with ZipFile(io.BytesIO(data)) as archive:
        names = archive.namelist()
        check(len(set(names)) == len(names) and all(n.startswith(prefix) for n in names), name)
        manifest = archive.read(prefix + "SHA256SUMS")
        checked = {}
        for line in manifest.decode("utf-8").splitlines():
            h, path = line.split("  ", 1)
            check(path not in checked and ".." not in path.split("/") and
                  re.fullmatch(r"[A-Za-z0-9_./-]+", path) and not path.startswith("/"), path)
            entry = archive.read(prefix + path)
            check(digest(entry) == h, f"{name}: member SHA-256 differs for {path}")
            checked[path] = entry
        check(set(names) == {prefix + p for p in (*checked, "SHA256SUMS")}, name)
    return checked


def decode_wrapper(data, samples, width, label):
    """Check and unpack the retained single-circuit QIO wrapper."""
    outer = json.loads(data)
    check(set(outer) == {"compression_format", "serialization_format", "serialization"} and
          outer["compression_format"] == outer["serialization_format"] == 2, label)
    decoder = zlib.decompressobj()
    payload = decoder.decompress(base64.b64decode(outer["serialization"], validate=True), 1 << 20)
    check(decoder.eof and not decoder.unused_data, label)
    batch = json.loads(payload)
    check(set(batch) == {"results", "success", "shots"} and batch["success"] is True and
          batch["shots"] == samples and len(batch["results"]) == 1, label)
    result = batch["results"][0]
    check(set(result) == {"data", "header", "shots", "success"} and result["success"] is True and
          result["shots"] == samples and result["header"] == {"name": "circuit-0", "n_qubits": width}, label)
    check(set(result["data"]) == {"counts", "memory"}, label)
    words = result["data"]["memory"]
    check(len(words) == samples and all(re.fullmatch(r"[01]{" + str(width) + "}", w) for w in words)
          and Counter(words) == result["data"]["counts"], label)
    return [int(w, 2) for w in words]


def verify_jobs(measured, audit):
    jobs = json.loads(measured["index.json"])["jobs"]
    index = json.loads(audit["index.json"])
    check(index["format"] == "algorithm-red-1-audit-evidence-v1" and
          index["measured_bundle_sha256"] == MEASURED_SHA256 and
          index["provider_confirmation_included"] is False, "audit index")
    expected_aliases = {f"{c}-S{i:02}" for c, (n, _, _) in CAMPAIGNS.items() for i in range(1, n + 1)}
    check(set(jobs) == expected_aliases and index["original_result_count"] == len(jobs) ==
          index["projected_proof_count"], "154 distinct campaign slot aliases")
    histograms, proofs = {}, {}
    present_sources = 0
    for campaign, (n_jobs, per_job, width) in CAMPAIGNS.items():
        for i in range(1, n_jobs + 1):
            slot = f"S{i:02}"
            alias = f"{campaign}-{slot}"
            logical_path = f"{campaign}/{slot}"
            job = jobs[alias]
            proof = json.loads(audit[f"proofs/{logical_path}.json"])
            check(all((row["campaign"], row["slot"], row["shots"], row["width"])
                      == (campaign, slot, per_job, width) for row in (job, proof)), alias)
            mask = job["xor_mask"]
            check(type(mask) is int and 0 <= mask < 2**width and proof["xor_mask"] == mask, alias)
            check(proof["provider_authenticated_in_this_review"] is False, alias)
            for key in ("circuit", "provider_result", "proof"):
                projected = {"circuit": "qasm", "provider_result": "result", "proof": "proof"}[key]
                check(proof[f"original_{projected}_sha256"] == job[f"archived_{key}_sha256"], alias)
            check(re.fullmatch(r"[0-9a-f]{64}", proof["original_job_record_sha256"]), alias)
            result = audit[f"results/{logical_path}.json"]
            check(digest(result) == proof["original_result_sha256"], alias)
            raw = decode_wrapper(result, per_job, width, alias)
            packing = measured[job["shot_file"]]
            check(digest(packing) == job["shot_sha256"] and
                  raw == [word for word, in iter_unpack("<H", packing)], alias)
            counts = Counter(w ^ mask for w in raw)
            expected = measured[job["histogram_file"]]
            check(digest(expected) == job["histogram_sha256"] and
                  {format(w, f"0{width}b"): count for w, count in counts.items()} == json.loads(expected), alias)
            source = audit.get(f"circuits/{logical_path}.qasm3")
            if source is None:
                check(proof["qasm_in_bundle"] is False and slot in index["retained_sources_withheld"][campaign], alias)
            else:
                check(proof["qasm_in_bundle"] is True and
                      slot not in index["retained_sources_withheld"].get(campaign, []) and
                      digest(source) == proof["original_qasm_sha256"], alias)
                present_sources += 1
            histograms[alias], proofs[alias] = counts, proof
        print(f"{campaign}: {n_jobs} original wrappers, {n_jobs * per_job:,} shot words and histograms matched")
    check(present_sources == index["original_qasm_count"] == 108, "source byte count")
    print("108 exact OpenQASM source exports checked against original source hashes")
    return histograms, proofs


def verify_sirius(audit):
    table = json.loads(audit["sirius-control-totals.json"])
    first_minus_second, observed = [], []
    totals = Counter()
    check(table["target"] == 1287 and len(table["pairs"]) == 10, "Sirius control design")
    for first, second in table["pairs"]:
        check({first["arm"], second["arm"]} == {"C03", "B0"}, "Sirius arm labels")
        check(all(row["shots"] == 600 and 0 <= row["exact_count"] <= 600
                  for row in (first, second)), "Sirius shot counts")
        difference = first["exact_count"] - second["exact_count"]
        first_minus_second.append(difference)
        observed.append(difference if first["arm"] == "C03" else -difference)
        for row in (first, second):
            totals[row["arm"]] += row["exact_count"]
    check(sum(pair[0]["arm"] == "C03" for pair in table["pairs"]) == 5 and
          totals == {"C03": 2512, "B0": 1928} and all(x > 0 for x in observed), "Sirius matched contrast")
    cutoff = abs(sum(observed))
    all_pairs = sum(first_minus_second)
    distribution = [2 * sum(choice) - all_pairs for choice in combinations(first_minus_second, 5)]
    adverse = sum(abs(candidate) >= cutoff for candidate in distribution)
    check((adverse, len(distribution)) == (2, 252), "Sirius randomization p-value")
    print("Sirius matched control (outside the 154 jobs): C03 2512/6000; B0 1928/6000; "
          "10/10 positive pairs; exact two-sided p=2/252")


def verify_emerald(histograms, proofs):
    matched = {"BOTH": (1, 16, 25, 40), "CUT5": (5, 19, 27, 37),
               "CUT6": (4, 15, 26, 38), "CUT56": (2, 20, 29, 39)}
    control_mask = sum(1 << bit for bit in (2, 5, 6, 9, 10))
    contexts = {"bit 6 only": 1 << 6, "bits 2 and 6": (1 << 2) | (1 << 6)}
    expected = {"bit 6 only": [(236, 258), (228, 241), (22, 233), (13, 233)],
                "bits 2 and 6": [(12, 128), (5, 121), (113, 125), (132, 137)]}
    for name, pattern in contexts.items():
        outputs = {}
        for arm, slots in matched.items():
            subset = Counter()
            for slot in slots:
                alias = f"Emerald50-S{slot:02}"
                check(proofs[alias]["configuration"] == arm, alias)
                subset.update(histograms[alias])
            n = sum(count for word, count in subset.items() if word & control_mask == pattern)
            yes = sum(count for word, count in subset.items() if word & control_mask == pattern and word & (1 << 11))
            outputs[arm] = (yes, n)
        check(list(outputs.values()) == expected[name], f"Emerald context {name}: {outputs}")
        print("Emerald50 " + name + ": " + ", ".join(f"{k} {a}/{n}" for k, (a, n) in outputs.items()))


def measured_features(histogram, branch):
    """Mean and sample covariance of the mean for four Z-readout features."""
    select = tuple(i for i in range(11) if branch & (1 << i))
    other = tuple(i for i in range(11) if i not in select)
    n = sum(histogram.values())
    first = [0.0] * 4
    second = [[0.0] * 4 for _ in range(4)]
    for word, count in histogram.items():
        signs = [1 - 2 * ((word >> i) & 1) for i in range(12)]
        target = signs[11]
        selected = sum(signs[i] for i in select) / len(select)
        complement = sum(signs[i] for i in other) / len(other)
        feature = (target, selected, complement, target * selected)
        for i, value in enumerate(feature):
            first[i] += count * value / n
            for j, term in enumerate(feature):
                second[i][j] += count * value * term / n
    covariance = [[(second[i][j] - first[i] * first[j]) / (n - 1)
                   for j in range(4)] for i in range(4)]
    return first, covariance


def same_values(actual, expected):
    return len(actual) == len(expected) and all(
        math.isclose(a, b, rel_tol=0, abs_tol=1e-12) for a, b in zip(actual, expected))


def verify_garnet(measured, audit, histograms, proofs):
    index = json.loads(audit["index.json"])
    legacy = json.loads(measured["garnet-learning-lineage.json"])
    parent = index["initial_sirius42_checkpoint_sha256"]
    used = set()
    for i, pinned in enumerate(legacy["episodes"], start=1):
        label = f"L{i:02}"
        episode = json.loads(audit[f"garnet/{label}.json"])
        check(episode["episode"] == pinned["episode"] == label and
              episode["parent_sha256"] == pinned["parent_sha256"] == parent and
              episode["child_sha256"] == pinned["child_sha256"], f"{label}: checkpoint chain")
        desc = episode["original_receipt_sha256"]
        check(set(desc) == {"decisionReceipt", "diagnosticReceipt", "nativeInput", "outcome",
                            "retained-child", "updateReceipt", "validationReceipt"} and
              all(re.fullmatch(r"[0-9a-f]{64}", h) for h in desc.values()), label)
        links = episode["recorded_update_links"]
        check(links["validation_accepted"] is True and links["input_sha256"] == desc["nativeInput"] and
              links["outcome_sha256"] == desc["outcome"] and
              links["candidate_sha256"] == desc["retained-child"] == episode["child_sha256"], label)
        roles = set()
        check(len(episode["records"]) == len(pinned["records"]) == 6, label)
        for job, older in zip(episode["records"], pinned["records"]):
            alias = job["record"]
            branch, role = job["branch"], job["role"]
            proof = proofs[alias]
            check(alias not in used and proof["campaign"] == "Garnet42" and
                  all(job[k] == older[k] for k in ("record", "branch", "role")) and
                  (branch, role) == (proof["branch"], proof["role"]) and
                  job["proof_sha256"] == proof["original_proof_sha256"], alias)
            mean, covariance = measured_features(histograms[alias], branch)
            check(same_values(mean, job["means"]) and
                  len(job["covariance_of_mean"]) == 4 and
                  all(same_values(a, b) for a, b in zip(covariance, job["covariance_of_mean"])), alias)
            used.add(alias)
            roles.add((branch, role))
        check(roles == {(b, r) for b in BRANCHES for r in ("baseline", "plus", "minus")}, label)
        contributions = episode["recorded_within_job_variance"]
        check(len(contributions) == 4 and {(row["branch"], row["role"]) for row in contributions}
              == {(b, r) for b in BRANCHES for r in ("plus", "minus")}, label)
        error = math.sqrt(math.fsum(row["variance"] for row in contributions))
        difference = episode["loss_plus"] - episode["loss_minus"]
        threshold = episode["signal_threshold"]
        check(same_values([difference, error], [episode["recorded_loss_difference"],
                                               episode["recorded_standard_error"]]) and
              threshold == 1.96 and 0 < episode["radius"] < 1 and error > 0, label)
        update = abs(difference) > threshold * error
        check(episode["recorded_branch_disposition"] ==
              ("UPDATED" if update else "HOLD_MEASUREMENT_SENSITIVITY") and
              episode["core_clock"] == pinned["core_clock"] and
              episode["core_clock"][1] - episode["core_clock"][0] == 1 and
              episode["branch_clock"] == pinned["branch_clock"] and
              episode["branch_clock"][1] - episode["branch_clock"][0] == int(update) and
              episode["changed_branch_angles"] == pinned["changed_branch_angles"] == (32 if update else 0), label)
        parent = episode["child_sha256"]
        gate = "update" if update else "hold"
        print(f"Garnet {label}: six shot-derived means/covariances matched; "
              f"recorded-loss gate {gate} (|z|={abs(difference) / error:.6f})")
    check(len(used) == 18 and sum(proofs[a]["shots"] for a in used) == 14400 and
          parent == legacy["b105_sha256"] == index["b105_checkpoint_sha256"],
          "18-job custody join and B105 hash links")
    print("Garnet: matched 18 physical jobs to three recorded update links through B105. "
          "Optimizer and checkpoint bytes are outside this public replay.")


def verify_algo1557(measured, emerald_counts):
    """Run the exact packaged reference and five tests in isolated Python."""
    with TemporaryDirectory() as temporary:
        base = Path(temporary)
        for name, data in measured.items():
            if name.startswith("algo-1557/"):
                out = base / name
                out.parent.mkdir(exist_ok=True, parents=True)
                out.write_bytes(data)
        source = base / "algo-1557"
        for filename in ("hybrid_example.py", "relational_operations/__init__.py",
                         "relational_operations/core.py"):
            public = ROOT / "02-algorithms/1557/current" / filename
            check(public.read_bytes() == (source / filename).read_bytes(), f"ALGO-1557 source: {filename}")
        runner = [sys.executable, "-I", "-S", "-B", "-c"]
        entry = ("import runpy, sys; sys.path.insert(0, sys.argv.pop(1)); "
                 "runpy.run_path(sys.argv.pop(1), run_name='__main__')")
        args = [str(source), str(source / "hybrid_example.py")]
        ideal = subprocess.check_output(runner + [entry] + args, text=True)
        ideal_report = json.loads(ideal)
        check(ideal_report["source"] == "ideal_simulated_circuit" and
              ideal_report["joint_table_recovered_exactly"] is True and
              ideal_report["P(C=1 | A=1, B=0)"] == "1", "ALGO-1557 ideal replay")
        triple = Counter()
        for word, n in emerald_counts.items():
            triple["".join(str((word >> bit) & 1) for bit in (5, 6, 11))] += n
        check(sum(triple.values()) == 800, "Emerald S04 projection")
        counts_file = base / "emerald-s04.json"
        counts_file.write_text(json.dumps(triple), encoding="utf-8")
        experiment = subprocess.check_output(runner + [entry] + args + ["--counts", str(counts_file)], text=True)
        measured_report = json.loads(experiment)
        check(measured_report["joint_table_recovered_exactly"] is True and
              measured_report["count"] == 800 and measured_report["observations_under_condition"] == 15 and
              measured_report["P(C=1 | A=1, B=0)"] == "2/3", "ALGO-1557 measured projection")
        tests = ("import sys, unittest; from pathlib import Path; "
                 "base=Path(sys.argv[1]); sys.path.insert(0, str(base)); "
                 "suite=unittest.defaultTestLoader.discover(str(base/'tests')); "
                 "result=unittest.TextTestRunner(verbosity=1).run(suite); "
                 "sys.exit(0 if result.testsRun == 5 and result.wasSuccessful() else 1)")
        subprocess.run(runner + [tests, str(source)], check=True)
        print(f"ALGO-1557: {sys.implementation.name} {sys.version.split()[0]}, stdlib only; "
              "ideal example, 800-shot Emerald32 S04 projection (2/3), and five tests passed")


def verify_public():
    measured = verified_zip(MEASURED, MEASURED_SHA256, "Algorithm-Red-1-Measured-Evidence/")
    audit = verified_zip(AUDIT, AUDIT_SHA256)
    histograms, proofs = verify_jobs(measured, audit)
    verify_sirius(audit)
    verify_emerald(histograms, proofs)
    verify_garnet(measured, audit, histograms, proofs)
    verify_algo1557(measured, histograms["Emerald32-S04"])
    print("Public audit: 154 original result wrappers and 137,200 physical readouts verified offline.")


def verify_owner(p):
    check(__debug__, "Owner verifier requires Python assertions. Omit -O.")
    def ld(f):return json.loads((p/f).read_bytes())
    def sha(f):return digest((p/f).read_bytes())
    a=ld('AUDIT-INDEX.json')
    assert not a['omissions'],a['omissions']
    for path,h in a['pinned_files']:assert sha(path)==h,path
    ids=set();shot_total=0
    for name,expected,n,roster_path in [
     ('Garnet42',42,800,'JOBS.json'),
     ('Emerald32',32,800,'JOBS.json'),
     ('Emerald50',50,1200,'PROVIDER_FINAL_RECONCILIATION.json')]:
     camp=p/'03-hardware'/name
     proof=a['proofs'][name];assert len(proof)==expected
     roster=json.loads((camp/roster_path).read_text())
     rows=roster.get('jobs') or roster['rows']
     assert set(proof)=={r.get('id') or r['jobId'] for r in rows}
     assert all(r['status']=='completed' for r in rows)
     assert not (set(proof)&ids);ids.update(proof)
     for job,rec in proof.items():
      f=ld(rec['proof'])
      assert sha(rec['proof'])==rec['proof_sha256'] and f['jobId']==job
      assert f['physicalMeasurement'] and f['shots']==n
      assert sum((f.get('counts') or f['logicalCounts']).values())==sum(f['rawCounts'].values())==n
      assert rec['raw'] and sha(rec['raw'])==rec['raw_sha256']==f['selectedRawResultSha256']
     shot_total+=expected*n
     print(f'{name}: {expected} provider jobs, {expected*n:,} shots and raw proof hashes')
    base=Path('03-hardware/Sirius30')
    rows=ld(base/'data/final-provider-job-audit.json')['jobs'];assert len(rows)==30 and all(x['status']=='completed' for x in rows)
    assert not (ids&{x['id'] for x in rows});ids.update(x['id'] for x in rows)
    assert sum(json.loads(x['parameters'])['shots'] for x in rows)==18000
    with (p/base/'data/job-summary.csv').open() as f: summary=list(csv.DictReader(f))
    assert len(summary)==30
    for r in summary:
     slot=f"S{int(r['slot']):02}"
     lr=ld(base/'data'/f'{slot}-qiskit-result.json')
     assert lr['job_id']==r['job_id'] and lr['success'] and lr['backend_name']=='QPU-SIRIUS-24PQ'
     assert sum(lr['results'][0]['data']['counts'].values())==600
     assert sha(base/'raw'/f'{slot}-provider-result.json')==r['raw_result_sha256']
     if sha(base/'circuits'/f'{slot}.qasm3')!=r['source_sha256']:
      # The archive may pin the transport QPY rather than the text circuit.
      assert sha(base/'circuits'/f'{slot}.qpy')==r['source_sha256'],slot
    shot_total+=18000
    print('Sirius30: 30 provider jobs, 18,000 shots and raw result hashes')
    assert len(ids)==154 and shot_total==137200
    m=ld('03-hardware/Garnet42/learning-audit/M04_THREE_LEARNING_EPISODES.json')
    child=sha('04-q256-B105/B105-CHECKPOINT.json');assert child==m['retainedFinalSha256']
    assert m['physicalLearningJobs']==18 and m['physicalLearningShots']==14400 and m['primaryUpdateCount']==3
    parent=m['initialParentSha256']
    for ep in m['episodes']:
     assert ep['parent']['sha256']==parent
     parent=ep['retainedChild']['sha256']
     for j in ep['physicalJobs']:
      assert a['proofs']['Garnet42'][j['jobId']]['proof_sha256']==j['proof']['sha256']
    assert parent==child
    q=ld('01-q128/q128/profile.json')
    v=sha('01-q128/q128/version.json')
    assert q['quantumParameters']==128 and q['sourceOrigin']=='retained-aer128' and v==ld('01-q128/lineage/RETENTION_MEASUREMENTS.json')['retention']['versionSha256']
    assert not any(re.search(r'golay|(?i:private\.dpapi)|(^|/)(GRANT|AUTHORITY|TOKEN|SECRET)\.',f.as_posix(),re.I) for f in p.rglob('*'))
    print('B105: 3 retained children and 18 physical learning jobs; q128 lineage separate')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--owner-archive", type=Path, help="path to the full privately retained evidence tree")
    args = parser.parse_args()
    if args.owner_archive is not None:
        verify_owner(args.owner_archive.resolve())
    elif (ROOT / "AUDIT-INDEX.json").is_file():
        verify_owner(ROOT)
    else:
        verify_public()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"Verification failed: {error}")
