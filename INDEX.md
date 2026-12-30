# Index

| Claim | Harness cases | Source at pin 0085a1ff885d6a446369cf73a4430f75af22be55 |
|---|---|---|
| 1 claim ID keylet | claim_id_start_0_to_1, claim_id_1_to_2, claim_id_41_to_42 | src/libxrpl/protocol/Indexes.cpp:493-497; include/xrpl/protocol/Indexes.h:294-296 |
| 2 claim ID field | claim_id_1_to_2 | include/xrpl/protocol/detail/sfields.macro:158 |
| 3 commit fields | amount_at_min, amount_below_min, net_locked_simple | include/xrpl/protocol/detail/transactions.macro:544-546 |
| 4 claim fields | state_waiting_quorum, state_success_destroyed | include/xrpl/protocol/detail/transactions.macro:556-558 |
| 5 quorum/replay | quorum_below, quorum_at, quorum_above, majority_3, majority_5, state_success_destroyed, state_failure_retryable, replay_after_destroy_missing | src/xrpld/app/tx/detail/XChainBridge.h:80-86 |
| 6 attestation structure | quorum_exact_majority_5, quorum_below_majority_5 | src/libxrpl/protocol/XChainAttestations.cpp:193-194 |
| 7 sequencing model | claim_id_start_0_to_1, claim_id_1_to_2 | Indexes.cpp:493-497 seq parameter |
| 8 accounting model | reward_split_even, reward_split_remainder, net_locked_fully_claimed, amount_zero_invalid, expiry_before, expiry_at, expiry_after, expiry_none | synthetic model in harness.py |
