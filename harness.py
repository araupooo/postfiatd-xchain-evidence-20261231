"""Stdlib-only synthetic model of postfiatd XChain claim/commit mechanics.
Model only: does not execute postfiatd. Pinned upstream commit
0085a1ff885d6a446369cf73a4430f75af22be55. See REPORT.md citations.
"""
import hashlib

def quorum_met(sigs, threshold):
    return sigs >= threshold and threshold > 0

def majority_threshold(n):
    return n // 2 + 1

def next_claim_id(current):
    return current + 1

def claim_state(exists, quorum, succeeded):
    # success destroys claim ID (replay prevention); failure keeps it
    if not exists:
        return 'missing'
    if not quorum:
        return 'waiting_quorum'
    if succeeded:
        return 'destroyed'
    return 'retryable'

def reward_split(total, signers):
    if signers <= 0:
        return (0, total)
    each = total // signers
    return (each, total - each * signers)

def net_locked(commits, claims):
    return sum(commits) - sum(claims)

def amount_ok(amount, min_amount):
    return amount >= min_amount and amount > 0

def expired(now_ledger, expiry_ledger):
    return expiry_ledger is not None and now_ledger > expiry_ledger

CASES = []
def case(cid, got, want):
    CASES.append((cid, got, want))

case('quorum_below', quorum_met(1, 2), False)
case('quorum_at', quorum_met(2, 2), True)
case('quorum_above', quorum_met(3, 2), True)
case('quorum_zero_threshold_invalid', quorum_met(5, 0), False)
case('majority_1', majority_threshold(1), 1)
case('majority_2', majority_threshold(2), 2)
case('majority_3', majority_threshold(3), 2)
case('majority_4', majority_threshold(4), 3)
case('majority_5', majority_threshold(5), 3)
case('claim_id_start_0_to_1', next_claim_id(0), 1)
case('claim_id_1_to_2', next_claim_id(1), 2)
case('claim_id_41_to_42', next_claim_id(41), 42)
case('state_missing', claim_state(False, True, True), 'missing')
case('state_waiting_quorum', claim_state(True, False, False), 'waiting_quorum')
case('state_success_destroyed', claim_state(True, True, True), 'destroyed')
case('state_failure_retryable', claim_state(True, True, False), 'retryable')
case('reward_split_even', reward_split(100, 4), (25, 0))
case('reward_split_remainder', reward_split(100, 3), (33, 1))
case('reward_split_one', reward_split(7, 1), (7, 0))
case('reward_split_zero_signers', reward_split(50, 0), (0, 50))
case('net_locked_simple', net_locked([100, 50], [30]), 120)
case('net_locked_fully_claimed', net_locked([100], [60, 40]), 0)
case('net_locked_none', net_locked([], []), 0)
case('amount_at_min', amount_ok(10, 10), True)
case('amount_below_min', amount_ok(9, 10), False)
case('amount_zero_invalid', amount_ok(0, 0), False)
case('amount_above_min', amount_ok(100, 10), True)
case('expiry_before', expired(100, 200), False)
case('expiry_at', expired(200, 200), False)
case('expiry_after', expired(201, 200), True)
case('expiry_none', expired(999999, None), False)
case('replay_after_destroy_missing', claim_state(False, True, True), 'missing')
case('quorum_exact_majority_5', quorum_met(3, majority_threshold(5)), True)
case('quorum_below_majority_5', quorum_met(2, majority_threshold(5)), False)

def main():
    lines = []
    passed = 0
    for cid, got, want in CASES:
        ok = got == want
        if ok:
            passed += 1
        lines.append('%s %s got=%r want=%r' % ('PASS' if ok else 'FAIL', cid, got, want))
    for line in lines:
        print(line)
    print('cases=%d passed=%d failed=%d' % (len(CASES), passed, len(CASES) - passed))
    print('results_sha256=' + hashlib.sha256(('\n'.join(lines) + '\n').encode()).hexdigest())
    if passed == len(CASES):
        print('HARNESS OK')
    else:
        print('HARNESS FAIL')
        raise SystemExit(1)

if __name__ == '__main__':
    main()
